"""Resolve players created by preceding actas in the same import batch."""
from copy import deepcopy

def refresh_new_player_ids(plan, lookup, normalize):
    refreshed=deepcopy(plan)
    for player in refreshed['alineaciones']:
        if player.get('jugador_id') is not None:
            continue
        rows=lookup('jugadores', {'licencia':'eq.'+player['licencia'],
                                 'select':'id,licencia,nombre_completo'})
        if len(rows)>1:
            raise ValueError('Licencia duplicada al guardar acta')
        if rows:
            row=rows[0]
            if str(row['licencia'])!=player['licencia'] or normalize(row['nombre_completo'])!=normalize(player['nombre_completo']):
                raise ValueError('Identidad nueva discrepante al guardar acta')
            player['jugador_id']=row['id']
    return refreshed

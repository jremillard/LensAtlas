"""US8379309B2/embodiment-1: zoom lens, 17 elements, 102.998 to 290.982 mm, f/4.1 to 6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d8, d21, d26, d32
    1: (102.9984, 4.10018, 5.9684, 34.9732, 5.0923, 15.9004, 3.8195, 15.571264),
    2: (173.1202, 5.2003, 3.5679, 59.6221, 5.9614, 7.4883, 0.9952, 27.829453),
    3: (290.9816, 5.99506, 2.1348, 76.7868, 2.0474, 0.9727, 0.9911, 54.709449),
}


def rows(d5, d8, d21, d26, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (88.5911, 5.0, (1.497, 81.6)),  # 1
        (1866.9759, 0.2, None),
        (71.3614, 1.2953, (1.66998, 39.2)),
        (41.7225, 7.0, (1.497, 81.6)),
        (148.2093, d5, None),  # 5
        (35.1861, 0.8, (1.62, 62.2)),
        (18.2682, 3.8874, (1.5225, 62.2)),
        (184.9511, d8, None),
        (-82.7848, 1.0371, (1.70154, 41.1)),
        (17.7068, 0.9174, None),  # 10
        (47.8668, 1.0445, (1.7859, 43.9)),
        (23.076, 0.8979, None),
        (26.2774, 3.0037, (1.94595, 18)),
        (60.0106, 1.5728, None),
        (INF, 9.4852, None),  # 15: stop
        (32.282, 5.7869, (1.497, 81.6)),
        (-33.4518, 1.0101, None),
        (38.3189, 0.8468, (1.68893, 31.2)),
        (16.3361, 0.859, None),
        (17.9336, 4.6621, (1.497, 81.6)),  # 20
        (-48.793, d21, None),
        (50.5312, 0.8, (1.7859, 43.9)),
        (17.448, 1.1695, None),
        (-99.3733, 2.5417, (1.7552, 27.5)),
        (-12.4049, 0.8, (1.72916, 54.7)),  # 25
        (32.0716, d26, None),
        (20.4929, 4.8694, (1.497, 81.6)),
        (-24.4428, 4.0237, None),
        (-17.4713, 1.4287, (1.91082, 35.2)),
        (-62.448, 1.1569, None),  # 30
        (52.6852, 2.0116, (1.6727, 32.2)),
        (-297.6902, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8379309B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

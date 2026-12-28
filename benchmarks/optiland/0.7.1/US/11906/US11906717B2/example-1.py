"""US11906717B2/example-1: zoom lens, 23 elements, 72.8 to 287.997 mm, f/4.55 to 5.85. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d23, d27, d31, d35
    1: (72.8, 4.54605, 16.6501, 3.2665, 35.1758, 9.687, 4.2909, 11.3199, 28.6871, 22.631179),
    2: (144.7974, 5.43172, 8.3925, 33.0367, 19.5944, 5.5015, 7.8833, 19.9125, 15.0691, 43.829317),
    3: (287.997, 5.85441, 4.2458, 62.7665, 4.0, 4.773, 3.9453, 36.7084, 1.0, 61.261432),
}


def rows(d6, d12, d19, d23, d27, d31, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (149.0293, 1.7, (1.90366, 31.3)),  # 1
        (90.2201, 0.2, None),
        (94.6947, 5.47, (1.497, 81.6)),
        (-1397.9052, 0.15, None),
        (71.4589, 5.86, (1.437, 95.1)),  # 5
        (960.248, d6, None),
        (-150.7398, 1.1, (1.58913, 61.3)),
        (61.4845, 1.5325, None),
        (4030.4763, 1.0, (1.59349, 67)),
        (30.7258, 0.01, (1.56732, 42.8)),  # 10
        (30.7258, 2.94, (1.84666, 23.8)),
        (59.5523, d12, None),
        (219.4495, 2.62, (1.87071, 40.7)),
        (-69.3302, 0.2, None),
        (36.1872, 5.29, (1.497, 81.6)),  # 15
        (-38.6611, 0.01, (1.56732, 42.8)),
        (-38.6611, 1.0, (2.001, 29.1)),
        (262.0546, 3.0, None),
        (INF, d19, None),  # 19: stop
        (-127.3572, 0.8, (1.84666, 23.8)),  # 20
        (226.5087, 0.01, (1.56732, 42.8)),
        (226.5087, 2.79, (1.8061, 33.3)),
        (-44.7184, d23, None),
        (342.1455, 2.45, (1.86966, 20)),
        (-38.6393, 0.01, (1.56732, 42.8)),  # 25
        (-38.6393, 0.6, (1.8061, 33.3)),
        (32.1349, d27, None),
        (67.746, 5.64, (1.65844, 50.9)),
        (-34.5895, 0.01, (1.56732, 42.8)),
        (-34.5895, 1.2, (1.92286, 20.9)),  # 30
        (-51.3411, d31, None),
        (-69.6444, 3.87, (1.85883, 30)),
        (-28.1286, 0.01, (1.56732, 42.8)),
        (-28.1286, 1.3, (1.8042, 46.5)),
        (110.5423, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11906717B2/example-1")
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

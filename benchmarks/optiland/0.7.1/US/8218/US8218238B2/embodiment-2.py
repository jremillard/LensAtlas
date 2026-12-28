"""US8218238B2/embodiment-2: zoom lens, 17 elements, 4.1 to 5.89 mm, f/1.66 to 1.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d27, d32
    1: (4.1, 1.66, 36.46, 0.82, 48.95, 13.09, 5.84),
    2: (22.33, 2.34, 7.73, 35.75, 14.02, 9.27, 9.66),
    3: (73.61, 2.88, 2.36, 47.39, 2.38, 11.74, 7.19),
    4: (7.57, 1.81, 21.8, 17.12, 32.65, 11.6, 7.33),
    5: (41.82, 2.65, 4.14, 42.74, 7.03, 9.24, 9.69),
    6: (5.89, 1.72, 27.22, 11.07, 38.7, 12.22, 6.71),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-16.1035, 0.0, 6.63311e-05, 0.0, -1.31635e-07, 0.0, -3.41046e-09, 0.0, 5.17685e-11, 0.0, -1.05754e-14),
    23: (6.01552, 1.79683e-05, 0.0, -2.14638e-06, 0.0, -5.35794e-09, 0.0, 2.06751e-10, 0.0, -1.24056e-12, 0.0),
    24: (-4.77821, 5.27602e-06, 0.0, -3.8048e-06, 0.0, 2.4014e-08, 0.0, -8.21649e-11, 0.0, 0.0, 0.0),
    28: (-0.0261498, 0.0, 1.95919e-05, 0.0, -2.23737e-07, 0.0, 1.72892e-09, 0.0, 2.17463e-11, 0.0, 0.0),
    29: (-8.0047, 0.0, 2.97023e-05, 0.0, -2.11847e-07, 0.0, 2.02969e-09, 0.0, 2.15789e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (346.791, 3.2, (1.84666, 23.9)),  # 1
        (79.138, 1.96, None),
        (106.54, 7.87, (1.56907, 71.3)),
        (-324.531, 0.2, None),
        (59.433, 8.61, (1.48749, 70.2)),  # 5
        (451.612, 0.2, None),
        (54.04, 4.55, (1.83481, 42.7)),
        (117.963, d8, None),
        (65.362, 1.15, (2.00069, 25.5)),
        (10.694, 3.89, None),  # 10
        (103.693, 1.0, (1.864, 40.6)),
        (30.808, 2.28, None),
        (-26.912, 0.85, (1.7725, 49.6)),
        (36.434, 1.09, None),
        (31.195, 3.1, (1.94595, 18)),  # 15
        (-53.422, d16, None),
        (INF, 2.73, None),  # 17: stop
        (91.77, 0.8, (1.883, 40.8)),
        (15.517, 4.2, (1.84666, 23.9)),
        (-25.464, 0.15, None),  # 20
        (-22.326, 0.8, (2.0033, 28.3)),
        (67.217, 4.75, None),
        (47.14, 3.0, (1.58313, 59.4)),
        (-26.349, 0.2, None),
        (-204.114, 1.5, (1.48749, 70.2)),  # 25
        (-34.133, 0.5, (1.80518, 25.4)),
        (-235.983, d27, None),
        (30.388, 3.6, (1.58313, 59.4)),
        (-48.342, 0.2, None),
        (89.777, 0.9, (1.92286, 18.9)),  # 30
        (28.686, 3.5, (1.51633, 64.1)),
        (-37.298, d32, None),
        (INF, 0.8, (1.5242, 60)),
        (INF, 2.43, (1.544, 70)),
        (INF, 1.5, None),  # 35
        (INF, 20.0, (1.58913, 61.1)),
        (INF, 0.5, (1.49831, 65.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8218238B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US8976271B2/example-7: zoom lens, 11 elements, 18.03 to 68.66 mm, f/2.88 to 5.94. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d21, d23
    1: (18.03, 2.88, 33.69, 1.1, 23.85, 0.77, 11.46, 6.32),
    2: (47.42, 4.57, 15.83, 14.03, 6.03, 2.42, 29.23, 5.03),
    3: (68.66, 5.94, 11.25, 20.22, 0.99, 16.5, 23.11, 6.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (7951.28, -8.46681e-06, 1.45376e-08, 0.0, 0.0),
    8: (0.372976, -1.13801e-05, -4.4967e-09, -4.98598e-10, 1.72434e-12),
    13: (-0.206246, -1.23394e-05, 1.79103e-07, -4.52541e-09, 2.60955e-11),
    14: (-58.6105, 8.28096e-06, 1.05159e-07, -2.3073e-09, 0.0),
    22: (1816.24, -1.28722e-05, 2.00678e-07, -8.68491e-10, 0.0),
    23: (1.08981, -2.12065e-05, 2.34886e-07, -9.22692e-10, 3.325e-13),
}  # fmt: skip


def rows(d6, d12, d20, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (219.691, 1.98, (1.84666, 23.9)),  # 1
        (77.011, 0.8, None),
        (110.857, 2.79, (1.7725, 49.6)),
        (-1566.128, 0.29, None),
        (57.811, 3.26, (1.7725, 49.6)),  # 5
        (516.857, d6, None),
        (1449.562, 1.45, (1.854, 40.4)),
        (17.597, 6.32, None),
        (-62.504, 1.16, (1.691, 54.8)),
        (79.992, 0.17, None),  # 10
        (27.282, 2.67, (1.94595, 18)),
        (61.859, d12, None),
        (15.625, 3.02, (1.85135, 40.1)),
        (127.225, 0.37, None),
        (13.245, 3.6, (1.7725, 49.6)),  # 15
        (2319.692, 0.7, (1.80518, 25.4)),
        (8.119, 1.97, None),
        (-1265.485, 1.74, (1.48749, 70.2)),
        (-42.123, 0.98, None),
        (INF, d20, None),  # 20: stop
        (INF, d21, None),
        (600.625, 5.12, (1.58313, 59.4)),
        (-35.796, d23, None),
        (INF, 1.21, (1.51633, 64.1)),
        (INF, 1.51, None),  # 25
        (INF, 0.6, (1.51633, 64.1)),
        (INF, 2.34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976271B2/example-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

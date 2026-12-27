"""US10690895B2/example-12: zoom lens, 16 elements, 12.304 to 98.479 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d13, d21, d24
    1: (12.304, 4.1, 0.598, 41.332, 23.807, 1.88, 4.438),
    2: (34.573, 4.1, 21.445, 20.494, 7.983, 6.012, 16.122),
    3: (98.479, 4.1, 40.743, 1.188, 0.913, 18.198, 11.014),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (5.4219, 2.888e-05, -9.5092e-08, -3.1381e-10),
    11: (-0.5456, 2.2461e-05, 1.4225e-07, -1.9185e-10),
    12: (-9.0527, 1.4885e-05, 4.7628e-08, -2.2602e-10),
    14: (0.0, -7.8664e-06, 1.8014e-08, -2.2097e-11),
    15: (0.0, 3.0706e-05, 1.2196e-08, 1.0207e-12),
}  # fmt: skip


def rows(d5, d12, d13, d21, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (73.887, 2.0, (1.85478, 24.8)),  # 1
        (56.556, 5.991, (1.497, 81.61)),
        (323.743, 0.15, None),
        (57.323, 3.99, (1.497, 81.61)),
        (192.585, d5, None),  # 5
        (199.559, 1.8, (1.883, 40.76)),
        (15.042, 8.44, None),
        (-43.065, 1.2, (1.497, 81.61)),
        (254.272, 7.448, (1.85478, 24.8)),
        (-25.917, 1.346, None),  # 10
        (-19.23, 1.2, (1.8061, 40.92)),
        (-54.478, d12, None),
        (INF, d13, None),  # 13: stop
        (23.015, 6.183, (1.58313, 59.38)),
        (-70.285, 0.481, None),  # 15
        (74.535, 5.214, (1.57099, 50.8)),
        (-37.787, 1.0, (1.83481, 42.73)),
        (-41.275, 0.501, None),
        (4240.886, 1.0, (1.90366, 31.32)),
        (16.865, 8.185, (1.497, 81.61)),  # 20
        (-27.974, d21, None),
        (941.015, 1.0, (1.883, 40.8)),
        (12.413, 3.212, (1.89286, 20.36)),
        (18.593, d24, None),
        (76.706, 1.0, (1.83481, 42.73)),  # 25
        (34.645, 0.3, None),
        (27.574, 6.203, (1.497, 81.61)),
        (-34.758, 21.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10690895B2/example-12")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

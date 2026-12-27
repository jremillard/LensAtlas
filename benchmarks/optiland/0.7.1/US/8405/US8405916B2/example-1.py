"""US8405916B2/example-1: zoom lens, 14 elements, 7.23 to 139.96 mm, f/1.83 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d16, d23, d26, d28
    1: (7.23, 1.83, 2.11, 39.56, 11.26, 10.6, 9.47, 1.294882),
    2: (48.39, 3.6, 37.02, 5.46, 9.07, 23.43, 14.87, 1.282251),
    3: (139.96, 4.0, 47.09, 1.32, 2.64, 38.71, 4.15, 1.284433),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    9: (-0.20233, 2.56286e-05, -3.27761e-05, 2.42283e-06, -1.73684e-07, -6.28855e-08, -3.01749e-09, -2.72191e-10, 2.93287e-10, -1.96319e-12, -2.16374e-12),
    10: (-0.940387, -1.19001e-05, -4.16204e-06, -1.42665e-06, -2.04117e-07, -1.93479e-08, 4.30139e-09, 8.46186e-10, -4.32552e-11, -7.74305e-12, 1.90035e-14),
    17: (-0.530481, -1.1381e-05, 8.55216e-06, 1.95274e-06, 8.0329e-09, -2.65021e-08, 5.06159e-10, 2.22806e-10, 3.98319e-12, -2.2829e-13, -1.2007e-14),
    19: (-1.24137, 1.54802e-05, -1.79087e-05, -2.37173e-07, -2.82094e-08, -1.89851e-08, -2.03466e-10, 1.78436e-10, -1.4018e-11, -1.30859e-12, -7.89098e-14),
    24: (-1.92754, 1.90489e-06, 5.02869e-06, 2.39479e-06, -1.81098e-07, -4.08024e-09, 1.65543e-09, -1.20661e-10, -3.15801e-13, 6.58939e-13, -2.56726e-14),
}  # fmt: skip


def rows(d7, d15, d16, d23, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (61.784, 1.7, (2.0033, 28.3)),  # 1
        (41.204, 5.11, (1.497, 81.5)),
        (96.04, 0.1, None),
        (69.73, 3.15, (1.43387, 95.1)),
        (189.387, 0.1, None),  # 5
        (51.65, 4.43, (1.72916, 54.7)),
        (249.664, d7, None),
        (-292.672, 1.0, (1.883, 40.8)),
        (11.36, 6.5, None),
        (-27.295, 0.8, (1.834, 37.2)),  # 10
        (700.903, 0.11, None),
        (36.65, 2.72, (1.94595, 18)),
        (-111.573, 0.7, None),
        (-48.737, 0.8, (1.883, 40.8)),
        (-54.372, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (13.226, 4.0, (1.741, 52.6)),
        (124.987, 0.86, None),
        (20.603, 0.86, (1.7552, 27.5)),
        (12.387, 3.1, None),  # 20
        (26.78, 0.72, (1.834, 37.2)),
        (10.533, 3.7, (1.497, 81.5)),
        (-172.392, d23, None),
        (27.026, 3.3, (1.6968, 55.5)),
        (-41.388, 1.0, (1.64769, 33.8)),  # 25
        (227.428, d26, None),
        (INF, 2.46, (1.51633, 64.1)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8405916B2/example-1")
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

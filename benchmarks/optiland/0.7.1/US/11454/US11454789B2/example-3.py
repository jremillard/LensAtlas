"""US11454789B2/example-3: zoom lens, 16 elements, 18.55 to 193.89 mm, f/3.61 to 6.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25, d29
    1: (18.55, 3.61, 0.8, 24.8262, 1.5618, 12.8679, 9.6114),
    2: (52.65, 4.92, 27.0028, 9.387, 4.437, 9.9927, 25.3844),
    3: (193.89, 6.5, 59.4955, 1.5701, 1.5823, 12.8474, 46.0827),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, -2.6299015e-20, -5.3068781e-06, -1.143827e-06, -2.3058017e-08, 7.1517232e-09, -4.2131489e-10, 4.122338e-13, 5.355565e-13),
    7: (0.0, 5.0194545e-20, 8.0182606e-06, -2.5500789e-06, 1.0946458e-07, 9.6260168e-09, -1.6472811e-09, -6.5815296e-11, 5.0705584e-12),
    11: (0.0, 0.0, 1.2060971e-04, -1.68488e-05, -6.8059737e-07, 3.3959991e-07, -1.0089682e-08, -1.7968462e-09, 9.6366238e-11),
    12: (0.0, 0.0, 7.5357454e-05, -1.5353623e-05, -7.6866139e-07, 3.0292907e-07, -6.7040513e-09, -1.825958e-09, 8.1861873e-11),
    14: (0.0, -4.3368087e-20, -2.4152137e-05, 4.5563435e-06, -8.0765904e-07, 2.0118759e-08, 1.139114e-08, -5.9411016e-10, -1.1851515e-10),
    15: (0.0, 0.0, 3.6670358e-05, 2.4607635e-06, 1.7156678e-08, 8.2464909e-09, 3.930247e-09, -4.7997045e-10, -7.2096952e-11),
    21: (0.0, 2.7755576e-18, -3.4759916e-05, -2.34907e-05, 1.0194977e-05, -2.5069026e-06, 3.7246002e-07, -3.1630404e-08, 1.0918861e-09),
    22: (0.0, 4.1633363e-18, 4.6910242e-05, -1.8600577e-05, 7.0410926e-06, -1.6887989e-06, 2.5682887e-07, -2.2651328e-08, 8.0416027e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (74.97977, 1.7, (1.72825, 28.46)),  # 1
        (50.13533, 7.51, (1.497, 81.61)),
        (528.12157, 0.15, None),
        (73.28678, 3.986, (1.618, 63.33)),
        (224.08849, d5, None),  # 5
        (36.13808, 1.6, (1.854, 40.38)),
        (11.035, 6.5, None),
        (-73.75388, 0.7, (1.83481, 42.72)),
        (45.82539, 4.965, (1.80809, 22.76)),
        (-22.63981, 0.615, None),  # 10
        (-18.12073, 0.7, (1.854, 40.38)),
        (-83.11136, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.44461, 4.457, (1.58313, 59.38)),
        (-99.99871, 0.54, None),  # 15
        (36.0969, 4.72, (1.48749, 70.24)),
        (-16.64378, 0.15, None),
        (-25.16182, 0.6, (1.762, 40.1)),
        (11.58278, 3.01, (1.497, 81.54)),
        (23.31982, 2.0, None),  # 20
        (16.36365, 4.977, (1.4971, 81.56)),
        (-22.04184, d22, None),
        (286.19107, 2.0, (1.85026, 32.27)),
        (-37.89491, 0.61, (1.618, 63.33)),
        (15.37393, d25, None),  # 25
        (-31.74285, 1.0, (1.60342, 38.03)),
        (-163.37264, 0.15, None),
        (31.57461, 3.702, (1.51823, 58.9)),
        (1115.63507, d29, None),
        (INF, 0.6, (1.54763, 54.99)),  # 30
        (INF, 0.81, None),
        (INF, 0.35, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.5, None),  # 35
        (INF, 0.7, (1.49784, 54.95)),
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11454789B2/example-3")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))

"""US11079573B2/example-2: telephoto lens, 26 elements, 271.53 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 271.53 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (430.7013, 7.07, (1.6727, 32.1)),  # 1
    (-727.3321, 0.4562, None),
    (165.972, 10.75, (1.43875, 94.66)),
    (-1120.2835, 20.2132, None),
    (105.9369, 13.91, (1.497, 81.54)),  # 5
    (-218.34, 3.16, (1.83481, 42.74)),
    (775.7212, 1.6106, None),
    (91.4829, 11.02, (1.497, 81.54)),
    (-267.53, 2.72, (1.91082, 35.25)),
    (141.8275, 22.215, None),  # 10
    (266.7587, 4.11, (1.80809, 22.76)),
    (-266.7587, 0.3002, None),
    (266.7635, 2.0, (1.8, 29.84)),
    (47.2925, 9.4871, None),
    (INF, 18.6296, None),  # 15: stop
    (61.1684, 1.81, (1.54814, 45.78)),
    (39.38, 6.6, (1.6968, 55.53)),
    (INF, 4.92, None),
    (36.1305, 2.3, (1.60342, 38.03)),
    (23.9164, 7.9, None),  # 20
    (415.3848, 2.28, (1.95906, 17.47)),
    (-91.476, 1.51, (1.734, 51.47)),
    (42.9219, 1.89, None),
    (-217.2372, 1.4, (1.801, 34.97)),
    (66.6268, 3.2077, None),  # 25
    (51.5518, 3.11, (1.90366, 31.31)),
    (INF, 1.0602, None),
    (-77.9583, 1.4, (1.80809, 22.76)),
    (145.8634, 4.4301, None),
    (133.6002, 4.28, (1.8061, 40.93)),  # 30
    (-60.7409, 0.6043, None),
    (53.252, 8.63, (1.65412, 39.68)),
    (-53.252, 1.9, (1.8, 29.84)),
    (154.3014, 4.2898, None),
    (95.5773, 0.9299, (1.883, 39.22)),  # 35
    (25.0, 5.6823, (1.64769, 33.84)),
    (-41.704, 3.4739, None),
    (-28.5997, 0.9299, (1.883, 39.22)),
    (32.6255, 6.225, (1.72825, 28.32)),
    (-32.626, 0.9299, (1.883, 39.22)),  # 40
    (90.0003, 0.0998, None),
    (41.4555, 7.1414, (1.51633, 64.06)),
    (-28.4851, 1.0999, None),
    (-45.96, 1.0, (2.00069, 25.46)),
    (-183.9994, 12.4693, None),  # 45
    (INF, 2.85, (1.5168, 64.2)),
    (INF, -0.00211, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    42: (0.0, 1.2333252e-05, -5.891929e-06, 1.0518027e-06, -7.4611206e-08, -6.0908137e-10, 2.0202664e-10, 9.0322454e-12, -2.5972863e-13, -4.5926328e-14, -2.309094e-15, 9.2336688e-18, 1.5179032e-17, -9.9739286e-20),
    43: (0.0, -3.1119594e-06, -1.8935455e-06, -2.3941012e-08, 4.6643329e-08, -2.7619026e-09, -1.9558951e-10, 5.476672e-12, 1.1429756e-12, 4.7917912e-14, -2.1781658e-15, -4.2333194e-16, -1.9302431e-17, 2.1632128e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11079573B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 45, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[44:-1])
)
print(json.dumps(out))

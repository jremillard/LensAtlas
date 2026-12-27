"""US11079573B2/example-3: telephoto lens, 26 elements, 271.48 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 271.48 / 2.88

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
    (85.3633, 0.9299, (1.883, 39.22)),  # 35
    (25.0, 5.4975, (1.6727, 32.17)),
    (-50.7899, 3.7099, None),
    (-33.6915, 0.93, (1.883, 39.22)),
    (36.1369, 6.5178, (1.5927, 35.31)),
    (-26.6455, 0.93, (1.883, 39.22)),  # 40
    (110.0012, 0.1999, None),
    (54.4445, 6.2259, (1.58313, 59.37)),
    (-34.3981, 0.1999, None),
    (-44.8554, 2.0633, (1.91082, 35.25)),
    (-85.1817, 12.7675, None),  # 45
    (INF, 2.85, (1.5168, 64.2)),
    (INF, -0.002386, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    43: (0.0, -3.8959022e-05, 1.0378129e-05, -1.4194112e-06, 6.2080412e-08, 1.8549226e-09, -2.0049916e-10, 1.6342794e-11, -8.6694797e-13, -7.181133e-14, -4.8216586e-16, 3.8289371e-16, 2.8750218e-17, -2.5260257e-18, 1.0988381e-19, 2.2652451e-21, -1.2822138e-21, 5.2444561e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11079573B2/example-3")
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

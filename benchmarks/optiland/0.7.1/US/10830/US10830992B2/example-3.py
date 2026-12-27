"""US10830992B2/example-3: zoom lens, 16 elements, 18.562 to 194.408 mm, f/3.61 to 6.5. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25, d27, d29
    1: (18.562, 3.61, 0.8, 22.927, 1.485, 3.562, 1.563, 18.947),
    2: (65.752, 5.45, 25.333, 4.526, 8.591, 8.538, 11.237, 16.893),
    3: (194.408, 6.5, 54.582, 1.436, 2.463, 12.273, 22.683, 28.982),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    6: (0.0, 5.9489831e-20, 3.3317471e-05, -1.0602309e-06, -1.8424144e-07, 1.2871194e-08, -6.1153209e-11, -1.814939e-11, 6.7379815e-13, 0.0, 0.0),
    7: (0.0, 3.9511741e-21, 3.0882086e-05, -1.8307406e-06, 2.6184353e-08, 5.8190261e-09, -9.7055271e-10, 7.7475782e-12, 1.3073137e-13, 0.0, 0.0),
    14: (0.0, 0.0, 2.9397718e-05, -4.3654816e-06, 1.7942032e-07, 1.2213072e-07, -9.764091e-09, -4.9894742e-10, 4.2884152e-11, 0.0, 0.0),
    15: (0.0, -7.8958738e-20, 7.1465901e-05, -4.9256857e-06, 5.6723298e-07, 8.6738357e-08, -8.7847359e-09, -3.3351354e-10, 2.9522644e-11, 0.0, 0.0),
    21: (0.0, 1.1843811e-19, -6.7317725e-05, 6.9008062e-06, -6.4244335e-07, -9.9583275e-09, 6.4411699e-09, -2.6847434e-10, -1.4111654e-11, 1.1510986e-12, -1.4260736e-14),
    22: (0.0, 0.0, 1.2230681e-05, 8.3632239e-06, -8.0693892e-07, -1.5523467e-08, 7.697838e-09, -2.8383497e-10, 6.658436e-12, 1.5517724e-12, -1.421496e-13),
    26: (0.0, -8.6736174e-20, -1.651237e-04, 1.4807192e-05, 1.5665174e-06, -3.16925e-07, -1.8203805e-09, 1.4765209e-09, -5.2262792e-11, 0.0, 0.0),
    27: (0.0, 0.0, -1.4948073e-04, 1.1190323e-05, 1.8223591e-06, -3.0535606e-07, -3.3842656e-09, 1.6966984e-09, -5.4110442e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d22, d25, d27, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (84.35548, 1.5, (1.6668, 33.05)),  # 1
        (49.86137, 7.135, (1.497, 81.61)),
        (914.30159, 0.15, None),
        (55.41642, 5.088, (1.497, 81.61)),
        (219.05663, d5, None),  # 5
        (77.54738, 1.4, (1.854, 40.38)),
        (14.00511, 7.482, None),
        (-23.40369, 0.71, (1.51742, 52.43)),
        (21.27185, 4.309, (1.84666, 23.78)),
        (-82.99347, 1.975, None),  # 10
        (-18.93869, 0.7, (1.83481, 42.74)),
        (-34.84765, d12, None),
        (INF, 0.8, None),  # 13: stop
        (18.10721, 3.0, (1.68948, 31.02)),
        (166.66591, 0.15, None),  # 15
        (20.04253, 4.615, (1.48749, 70.24)),
        (-26.40357, 0.15, None),
        (-81.0107, 0.6, (1.85025, 30.05)),
        (11.04283, 3.759, (1.48749, 70.24)),
        (20.77056, 2.0, None),  # 20
        (15.5912, 5.316, (1.497, 81.61)),
        (-22.66772, d22, None),
        (58.90229, 2.26, (1.80809, 22.76)),
        (-56.8401, 0.6, (1.83481, 42.74)),
        (16.70752, d25, None),  # 25
        (-52.64194, 1.0, (1.58313, 59.38)),
        (-465.69662, d27, None),
        (-268.68277, 4.238, (1.48749, 70.24)),
        (-30.27833, d29, None),
        (INF, 2.85, (1.54763, 54.99)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10830992B2/example-3")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

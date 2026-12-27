"""US11125983B2/example-6: zoom lens, 26 elements, 13.5 to 598.633 mm, f/2.9 to 5.68. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, d10, d12, d19, d22, d25
    1: (13.5, 2.9, 1.2, 1.2, 49.285, 96.09, 1.198),
    2: (142.315, 2.9, 40.215, 69.899, 2.025, 15.175, 21.66),
    3: (598.633, 5.68, 38.966, 92.346, 10.563, 5.023, 2.075),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    30: (0.0, 2.3150116e-06, 6.4184147e-09, -7.1258952e-11, 4.4140534e-13, -1.9049203e-15, 5.6746905e-18, -1.0996906e-20, 1.2384666e-23, -6.1124721e-27),
    34: (0.0, 4.7415505e-07, 6.5877762e-09, -6.9216211e-11, 4.3338142e-13, -1.9572115e-15, 6.5784048e-18, -1.5503257e-20, 2.2423809e-23, -1.4628348e-26),
}  # fmt: skip


def rows(d10, d12, d19, d22, d25):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (2758.42359, 2.98, (1.804, 46.53)),  # 1
        (152.67265, 1.787, None),
        (155.78881, 15.0, (1.43387, 95.18)),
        (-579.43924, 10.554, None),
        (311.40157, 6.877, (1.437, 95.1)),  # 5
        (-2543.96177, 0.12, None),
        (172.37716, 10.4, (1.43387, 95.18)),
        (INF, 0.12, None),
        (123.68284, 13.41, (1.43387, 95.18)),
        (INF, d10, None),  # 10
        (2719.51051, 2.27, (1.55032, 75.5)),
        (526.8988, d12, None),
        (242.77714, 1.05, (2.001, 29.13)),
        (23.20915, 7.158, None),
        (-62.9748, 4.2, (1.89286, 20.36)),  # 15
        (-27.163, 1.01, (1.8919, 37.13)),
        (262.01725, 0.3, None),
        (50.90026, 3.904, (1.92286, 20.88)),
        (-1873.9486, d19, None),
        (-88.84343, 0.91, (1.76385, 48.49)),  # 20
        (157.114, 1.6, (1.92286, 20.88)),
        (1415.06905, d22, None),
        (-64.30288, 1.18, (1.90043, 37.37)),
        (124.49, 3.41, (1.89286, 20.36)),
        (-223.3061, d25, None),  # 25
        (INF, 1.0, None),  # 26: stop
        (121.22165, 5.04, (1.804, 46.53)),
        (-102.06299, 0.12, None),
        (61.67459, 7.89, (1.497, 81.54)),
        (-64.43703, 0.12, None),  # 30
        (930.07725, 5.01, (1.43875, 94.66)),
        (-55.538, 1.17, (1.98613, 16.48)),
        (-139.39182, 2.95, None),
        (-100.54918, 1.0, (1.8061, 40.93)),
        (53.98672, 0.399, None),  # 35
        (49.88468, 2.736, (1.95906, 17.47)),
        (89.66151, 47.373, None),
        (34.67545, 6.63, (1.59551, 39.24)),
        (-208.47107, 5.615, None),
        (183.63292, 1.0, (1.95375, 32.32)),  # 40
        (20.619, 7.14, (1.60342, 38.03)),
        (-83.72382, 3.09, None),
        (-26.73383, 3.57, (1.59551, 39.24)),
        (-17.179, 0.9, (1.91082, 35.25)),
        (-49.878, 4.01, (1.51823, 58.9)),  # 45
        (-21.93393, 6.5, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 31.4, (1.54814, 45.78)),
        (INF, 14.8, (1.51633, 64.05)),
        (INF, 28.256, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11125983B2/example-6")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

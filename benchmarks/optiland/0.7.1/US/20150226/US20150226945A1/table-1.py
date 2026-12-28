"""US20150226945A1/table-1: zoom lens, 21 elements, 72.097 to 193.973 mm, f/4.15 to 4.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d5, d12, d17, d25, d28, d37
    1: (72.0974, 4.1474, 1.5, 24.0067, 16.461, 4.5426, 7.0924, 42.1153),
    2: (122.948, 4.0559, 22.9023, 16.6654, 2.4, 2.4692, 9.1658, 42.0209),
    3: (193.9726, 4.1269, 32.3677, 1.1, 8.5, 2.8188, 8.8162, 42.0727),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    18: (0.0, -2.96279e-06, -8.22788e-10, 2.42576e-14, 0.0),
    28: (0.0, -1.26926e-06, -3.93738e-09, 8.82062e-12, -2.02847e-14),
    29: (0.0, -9.2516e-07, 3.36839e-10, -2.5363e-11, 9.61516e-14),
}  # fmt: skip


def rows(d5, d12, d17, d25, d28, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (88.5064, 2.0, (1.92286, 20.9)),  # 1
        (69.0334, 7.48, (1.497, 81.6)),
        (-2244.1403, 0.15, None),
        (52.6438, 7.5, (1.437, 95.1)),
        (365.7737, d5, None),  # 5
        (-1884.0133, 1.4, (1.91082, 35.3)),
        (29.0818, 5.4, None),
        (-108.3065, 1.3, (1.48749, 70.4)),
        (32.1946, 4.08, (1.92286, 20.9)),
        (-6726.9797, 2.25, None),  # 10
        (-52.32, 1.4, (1.90366, 31.3)),
        (-231.82473, d12, None),
        (466.4764, 2.61, (1.74077, 27.8)),
        (-122.284, 0.1, None),
        (74.9842, 1.5, (1.92286, 20.9)),  # 15
        (40.5456, 3.8, (1.60311, 60.7)),
        (-1213.0433, d17, None),
        (118.4694, 3.0, (1.6935, 53.2)),
        (-157.7341, 0.15, None),
        (33.01776, 3.25, (1.497, 81.6)),  # 20
        (128.9784, 1.2, (1.8061, 33.3)),
        (35.3852, 3.7, None),
        (INF, 10.13, None),  # 23: stop
        (72.40901, 4.0, (1.48749, 70.4)),
        (-49.53014, d25, None),  # 25
        (104.08225, 2.38, (1.84666, 23.8)),
        (-85.38323, 0.8, (1.76802, 49.2)),
        (25.0888, d28, None),
        (31.01012, 4.58, (1.51633, 64.1)),
        (-42.29211, 1.0, (1.92286, 20.9)),  # 30
        (-75.11155, 3.0, None),
        (85.72552, 1.7, (1.618, 63.4)),
        (38.56, 5.32, None),
        (-35.34173, 2.49, (1.78472, 25.7)),
        (-26.5815, 4.3, None),  # 35
        (-28.77171, 1.5, (1.883, 40.8)),
        (-77.31388, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20150226945A1/table-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

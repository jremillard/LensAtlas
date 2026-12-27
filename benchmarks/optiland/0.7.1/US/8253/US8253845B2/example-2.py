"""US8253845B2/example-2: zoom lens, 9 elements, 5.17 to 24.39 mm, f/3.7 to 6.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19
    1: (5.17, 3.7, 0.3, 8.999, 4.423, 2.733, 0.002268),
    2: (11.23, 4.59, 4.174, 2.421, 4.247, 6.347, -0.001384),
    3: (24.39, 6.05, 10.192, 0.557, 12.523, 3.029, -0.007283),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (-6.55711029, 4.01561133e-03, -1.663955e-02, 1.07597038e-02, -7.05822762e-03, -5.83544908e-05, 1.77447515e-03, -8.62716167e-04, 1.38288874e-04),
    15: (-2.67719074, 5.45958779e-03, -1.45360131e-02, 2.01745582e-02, -1.64797372e-02, 5.02068731e-03, 9.05267254e-04, -1.01933758e-03, 2.09619936e-04),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (22.1703, 0.63, (1.94595, 17.98)),  # 1
        (14.9504, 2.37, (1.83481, 42.71)),
        (INF, d3, None),
        (231.8394, 0.54, (1.90366, 31.32)),
        (4.7932, 1.68, None),  # 5
        (INF, 0.51, (1.834, 37.16)),
        (8.8781, 0.17, None),
        (7.0183, 2.0, (1.94595, 17.98)),
        (40.0412, d9, None),
        (INF, 0.8, None),  # 10: stop
        (3.6584, 3.01, (1.58913, 61.14)),
        (-16.0421, 0.6, (1.92286, 18.9)),
        (INF, 0.2, None),
        (6.2951, 0.89, (1.60596, 26.92)),
        (3.643, d15, None),  # 15
        (10.0045, 1.84, (1.62299, 58.16)),
        (37.2256, d17, None),
        (INF, 0.85, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8253845B2/example-2")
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

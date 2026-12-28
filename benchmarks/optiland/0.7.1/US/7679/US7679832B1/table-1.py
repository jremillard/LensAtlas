"""US7679832B1/table-1: projection lens, 5 elements, 4.33 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.33 / 2

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (0.0, 0.00027529, -4.2864e-06, 2.6117e-08),
    2: (-0.7509, 1.6735e-05, 1.0624e-05, -2.001e-07),
    3: (-155.18, 4.5886e-05, -1.6573e-06, 3.5963e-08),
    4: (0.5444, -5.5833e-05, -1.8614e-06, -4.0002e-11),
    6: (-8.0789, 0.00016792, -6.4255e-06, -5.6195e-08),
    7: (-2.1242, -0.0005444, 2.1355e-05, -4.2595e-07),
    8: (-4.2559, -0.0012978, 3.6984e-05, -4.9789e-07),
    9: (-125.51, 0.00024693, -4.3858e-06, -2.7579e-08),
    10: (-13.922, 0.00034499, -6.878e-06, 1.0388e-07),
    11: (-1.0226, 9.2633e-05, -6.0336e-07, 8.1746e-08),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (-90, 1.24, (1.53, 55.75)),  # 1
    (4.35, 6.84, None),
    (55, 1.55, (1.61, 26.65)),
    (-18.59, 13.52, None),
    (INF, 5.04, None),  # 5: stop
    (21.1, 2.44, (1.53, 55.75)),
    (-8.41, 0.37, None),
    (-6.23, 1.1, (1.61, 26.65)),
    (89.99, 0.32, None),
    (11.02, 3.57, (1.53, 55.75)),  # 10
    (-7.82, 2.0, None),
    (INF, 9.0, (1.57, 56.13)),
    (INF, 1.0, None),
    (INF, 1.05, (1.52, 58.57)),
    (INF, 1.91, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7679832B1/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

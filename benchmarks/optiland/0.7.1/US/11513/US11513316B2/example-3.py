"""US11513316B2/example-3: camera lens, 10 elements, 18.456 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 18.456 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.5048, 1.6587, (2.001, 29.1)),  # 1
    (16.0605, 0.4, None),
    (9.1135, 0.6, (1.69384, 53.1)),
    (5.7177, 3.853, None),
    (INF, 2.2075, None),  # 5: stop
    (-58.8092, 2.5278, (1.83481, 42.7)),
    (-5.4706, 0.005, (1.56732, 42.8)),
    (-5.4706, 0.45, (1.84666, 23.8)),
    (-20.1424, 1.163, None),
    (-8.3145, 0.5, (1.69895, 30)),  # 10
    (69.1883, 0.005, (1.56732, 42.8)),
    (69.1883, 3.4076, (2.001, 29.1)),
    (-10.7881, 2.613, None),
    (-33.9521, 2.3591, (1.772, 50)),
    (-14.0739, 1.3, None),  # 15
    (-18.9964, 0.65, (1.80809, 22.8)),
    (-33.4056, 15.266275, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -1.61457e-04, 7.00707e-06, -1.73998e-07, 1.71888e-09, 0.0, 0.0),
    4: (-0.531488, 1.8377e-04, 9.56358e-06, 2.361e-07, 4.57222e-09, 0.0, 0.0),
    14: (0.0, -3.34972e-05, -1.35259e-06, 4.1871e-08, -6.42356e-10, 0.0, 0.0),
    15: (-2.04613, -5.18764e-05, -2.72762e-07, -7.09851e-09, 6.26453e-10, -1.31377e-11, 5.97116e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11513316B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

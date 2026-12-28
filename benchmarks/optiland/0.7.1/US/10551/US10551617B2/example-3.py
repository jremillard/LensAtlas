"""US10551617B2/example-3: miniature camera lens, 3 elements, 3.25 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -4.377
STOP = 1
EPD = 3.25 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.108, 1.67, (1.497, 81.54)),
    (-1.372, 0.05, None),
    (-1.247, 0.3, (1.63387, 23.38)),
    (-1.147, 0.5, (1.68948, 31.02)),  # 5
    (-2.255, 2.13, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.183, 4.82992e-03, 7.27948e-03, -1.01893e-02),
    3: (-1.251, 9.05011e-02, -6.32413e-02, -9.77958e-03),
    4: (-0.174, 1.50072e-01, -2.2385e-02, 3.63989e-03),
    5: (-5.311, -1.10811e-01, 8.05052e-02, -1.12041e-01),
    6: (-2.916, 1.66386e-02, 3.46597e-03, 2.78824e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551617B2/example-3")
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
lens.surfaces.add(index=len(ROWS) + 1, radius=IMAGE_RADIUS)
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

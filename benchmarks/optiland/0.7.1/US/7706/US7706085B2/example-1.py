"""US7706085B2/example-1: camera lens, 5 elements, 25.38 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 25.38 / 2.9

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    9: (-999.0134, -1.752e-05, 5.9396e-08, -1.9307e-09, 1.1985e-12),
    10: (-0.4098, 3.1377e-06, 2.1734e-08, -5.7979e-10, -1.2876e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.064, 2.8, (1.8061, 33.27)),  # 1
    (36.465, 0.13, None),
    (16.356, 0.95, (1.6968, 55.53)),
    (7.966, 5.57, None),
    (INF, 7.7, None),  # 5: stop
    (-10.584, 0.83, (1.7552, 27.51)),
    (84.666, 3.36, (1.6968, 55.53)),
    (-16.611, 0.15, None),
    (670.61, 4.2, (1.7425, 49.3)),
    (-13.77, 29.75, None),  # 10
    (INF, 4.57, (1.51633, 64.14)),
    (INF, 1.06, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7706085B2/example-1")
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

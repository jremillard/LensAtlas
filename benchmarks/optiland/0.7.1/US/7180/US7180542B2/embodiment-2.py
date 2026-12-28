"""US7180542B2/embodiment-2: zoom lens, 12 elements, 5 to 24 mm, f/3.4 to 3.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d19, d23, d29
    1: (5.0, 3.4, 0.74, 12.947, 7.22, 2.047, 1.103795),
    2: (15.0, 3.24, 10.019, 3.669, 2.057, 7.21, 1.108973),
    3: (24.0, 3.24, 12.717, 0.97, 3.601, 5.665, 1.111303),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 1.864068e-03, -4.1315515e-05, 1.5957856e-06),
    10: (0.0, 1.5462609e-03, -1.0995458e-05, 5.4077447e-06),
    20: (0.0, 9.1946129e-05, 2.318329e-06, 2.3697079e-07),
    24: (0.0, -8.4583166e-04, 7.564255e-05, -7.6037481e-06),
    25: (0.0, -3.059535e-04, 5.5919456e-05, -6.7864381e-06),
}  # fmt: skip


def rows(d8, d13, d19, d23, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (133.325, 0.85, (1.84666, 23.82)),  # 1
        (15.888, 2.025, None),
        (INF, 11.6, (1.84666, 23.82)),
        (INF, 0.1, None),
        (35.391, 3.035, (1.63854, 55.62)),  # 5
        (-26.543, 0.1, None),
        (16.974, 2.515, (1.58913, 61.11)),
        (151.53, d8, None),
        (-38.77, 0.8, (1.522, 52.2)),
        (6.55, 2.062, None),  # 10
        (-4.749, 0.75, (1.7545, 51.57)),
        (73.988, 1.71, (1.84666, 23.82)),
        (-11.055, d13, None),
        (INF, 0.43, None),  # 14: stop
        (16.559, 1.509, (1.78831, 47.32)),  # 15
        (-74.508, 6.564, None),
        (12.712, 2.956, (1.48749, 70.44)),
        (-8.644, 0.85, (1.84666, 23.82)),
        (-45.947, d19, None),
        (7.626, 0.95, (1.84506, 23.66)),  # 20
        (5.238, 1.0, None),
        (6.734, 2.366, (1.58267, 46.43)),
        (185.136, d23, None),
        (-23.0, 2.0, (1.5251, 56.38)),
        (-16.473, 0.45, None),  # 25
        (INF, 1.3, (1.5168, 64.2)),
        (INF, 0.6, None),
        (INF, 0.7, (1.5168, 64.2)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7180542B2/embodiment-2")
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

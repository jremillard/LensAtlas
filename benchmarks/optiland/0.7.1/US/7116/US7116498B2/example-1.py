"""Ultra wide projection lens with a curved mirror, 6.292 mm, F/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.9617, -2.21228e-08, 1.19295e-12, -1.00952e-17, 0.0),
    3: (-16.60312, -1.23716e-08, 2.15739e-13, 5.17424e-18, -1.41079e-22),
    4: (2.9617, -2.21228e-08, 1.19295e-12, -1.00952e-17, 0.0),
    6: (-1.79485, 8.17503e-06, -2.46046e-09, 2.68911e-12, -2.33695e-15),
    16: (0.0, -4.75118e-06, 7.45378e-10, -2.22092e-11, 5.37937e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -185.008, "mirror"),  # 1
    (-428.258, -15.0, 1.49744),
    (-223.054, 15.0, "mirror"),
    (-428.258, 96.743, None),
    (84.086, 5.024, 1.5251),  # 5
    (26.998, 23.816, None),
    (-114.999, 2.945, 1.84666),
    (62.868, 84.694, None),
    (645.654, 7.709, 1.834),
    (-249.064, 3.449, None),  # 10
    (200.243, 10.0, 1.834),
    (-1494.025, 50.192, None),
    (63.194, 5.323, 1.713),
    (73.458, 54.217, None),
    (INF, 9.565, None),  # 15
    (-112.377, 1.166, 1.8016),
    (113.837, 0.398, None),
    (35.191, 3.325, 1.80518),
    (32.692, 2.729, None),
    (49.957, 13.519, 1.497),  # 20
    (-36.811, 0.1, None),
    (-213.919, 7.251, 1.8061),
    (51.043, 3.021, None),
    (68.827, 11.799, 1.497),
    (-71.273, 24.218, None),  # 25
    (86.839, 10.539, 1.497),
    (-72.559, 5.0, None),
    (INF, 35.5, 1.5168),
    (INF, 23.0, 1.84666),
    (INF, 1.0, 1.4601),  # 30
    (INF, 0.7, 1.5168),
    (INF, 1.872972, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116498B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

"""Ultra wide projection lens with a curved mirror, 6.2 mm, F/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (1.80442, 0.0, -5.90468e-08, 0.0, 5.65345e-12, 0.0, -7.83526e-17, 0.0, 0.0),
    3: (-11.3, 2.4653e-07, -4.3997e-08, 1.5273e-13, 1.9925e-12, 0.0, -1.9109e-19, 0.0, -1.4343e-21),
    4: (1.80442, 0.0, -5.90468e-08, 0.0, 5.65345e-12, 0.0, -7.83526e-17, 0.0, 0.0),
    6: (-1.42191, 0.0, 7.55135e-06, 0.0, -2.45815e-10, 0.0, 3.08865e-13, 0.0, -7.07439e-15),
    18: (0.0, 0.0, -5.86994e-06, 0.0, 6.83655e-10, 0.0, -5.54734e-11, 0.0, 1.56926e-13),
    25: (1.90786, 0.0, 3.29145e-06, 0.0, 2.60907e-09, 0.0, -4.14998e-12, 0.0, 5.84924e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -185.008, "mirror"),  # 1
    (-266.159, -15.0, 1.49744),
    (-142.277, 15.0, "mirror"),
    (-266.159, 82.441, None),
    (48.709, 2.967, 1.5251),  # 5
    (25.121, 19.049, None),
    (-95.514, 2.318, 1.84666),
    (46.558, 12.948, None),
    (INF, 75.0, 1.5168),
    (INF, 0.234, None),  # 10
    (262.499, 28.1, 1.834),
    (-193.693, 13.655, None),
    (65.519, 11.644, 1.834),
    (155.375, 48.383, None),
    (41.361, 4.001, 1.713),  # 15
    (69.312, 0.1, None),
    (INF, 3.956, None),
    (-633.631, 5.945, 1.8061),
    (65.188, 2.825, None),
    (-148.298, 2.559, 1.80518),  # 20
    (68.982, 0.507, None),
    (39.761, 8.767, 1.497),
    (-28.923, 0.107, None),
    (-975.122, 2.559, 1.8061),
    (52.856, 25.407, None),  # 25
    (109.232, 8.203, 1.497),
    (-91.908, 0.107, None),
    (117.155, 9.268, 1.497),
    (-72.075, 5.0, None),
    (INF, 35.5, 1.5168),  # 30
    (INF, 23.0, 1.84666),
    (INF, 1.0, 1.4601),
    (INF, 0.7, 1.5168),
    (INF, 1.036073, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116498B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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

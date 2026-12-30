"""Wide-angle lens, 8 elements, 5.937 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (9.898, -0.00052643, -3.7881e-06, 7.3542e-07, -6.3346e-08, 2.2864e-09, -3.4393e-11, 2.1856e-15, 1.1945e-16, 2.8708e-18),
    7: (0.083998, 4.4298e-05, -3.8295e-06, 6.1342e-07, -2.8578e-08, 7.2265e-10, -6.4129e-12, -4.6093e-15, -1.9368e-16, -6.7051e-18),
    12: (9.2567, -0.00021889, 2.2568e-06, -1.8671e-07, 5.6985e-09, -4.3425e-11, 6.4076e-15, 2.5096e-16, 2.6253e-18, -1.3454e-19),
    13: (-4.5949, -2.205e-05, -7.6684e-07, 8.5361e-08, -2.6389e-09, 6.6962e-11, 1.4775e-14, 6.9632e-17, -2.4894e-18, -3.329e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -4.69, None),  # 1
    (-1953.929, 0.388, 1.5891),
    (4.385, 1.653, None),
    (29.476, 1.162, 1.7552),
    (72.748, 3.768, None),  # 5
    (19.469, 3.809, 1.6192),
    (-8.143, 0.703, None),
    (51.936, 3.189, 1.497),
    (-10.89, 0.107, None),
    (-14.525, 0.542, 1.7618),  # 10
    (17.706, 0.541, None),
    (23.167, 2.627, 1.8513),
    (-17.279, 0.116, None),
    (16.818, 4.68, 1.734),
    (-17.208, 0.108, None),  # 15
    (-16.743, 0.915, 1.8467),
    (16.359, 1.873, None),
    (INF, 0.9, 1.5168),
    (INF, 1.845, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12724242B2/table-1")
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
            material=IdealMaterial(index) if index else "air",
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

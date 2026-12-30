"""Wide-angle lens, 10 elements, 20.2 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5241, -1.10225e-05, -2.84986e-09, -8.83468e-11, -3.30023e-14),
    4: (-1.2716, 2.31803e-05, 3.75925e-09, 2.32637e-10, -3.37989e-13),
    5: (-1.2538, 3.04922e-07, 3.27983e-09, -2.2526e-11, 2.77982e-14),
    17: (-10.7414, 4.25887e-06, 1.37568e-08, 2.57088e-11, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.4, 2.0, 1.6779),  # 1
    (14.7, 8.8, None),
    (40.93, 1.5, 1.741),
    (31.487, 9.55, None),
    (-44.271, 2.0, 1.49782),  # 5
    (34.432, 15.0, 1.8044),
    (-144.886, 12.46, None),
    (INF, 6.42, None),
    (119.763, 8.74, 1.49782),
    (-28.514, 1.0, 1.7728),  # 10
    (-70.685, 0.99, None),
    (34.375, 10.24, 1.49782),
    (-87.851, 4.21, None),
    (69.68, 5.54, 1.49782),
    (-78.466, 1.39, 1.8061),  # 15
    (23.736, 9.6, 1.58913),
    (-52.519, 39.088257, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8867147B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

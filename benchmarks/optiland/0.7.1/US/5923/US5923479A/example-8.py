"""Wide-angle lens, 9 elements, 18.09953 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-1.0, -3.4883e-10, 1.1676e-12, -2.048e-15, 1.3357e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (148.2742, 6.0, 1.48749),  # 1
    (-531.9848, 3.5, None),
    (89.5725, 3.0, 1.51633),
    (24.4244, 7.1664, None),
    (-554.3703, 3.5113, 1.62041),  # 5
    (29.8152, 21.9833, None),
    (-484.2359, 6.365, 1.76182),
    (-63.0567, 35.5037, None),
    (INF, 1.5, None),
    (47.6645, 1.3, 1.7495),  # 10
    (28.2495, 3.2818, None),
    (-95.7621, 6.9451, 1.78472),
    (-72.9705, 8.3344, None),
    (44.3748, 5.2658, 1.48749),
    (-57.8329, 11.4051, None),  # 15
    (45.0036, 1.5, 1.76182),
    (27.9254, 2.4529, None),
    (39.948, 5.2851, 1.48749),
    (-61.0752, 1.2, None),
    (1483000.0, 0.0, 1001.0),  # 20
    (INF, 2.0, 1.694),
    (INF, 1.5, None),
    (INF, 10.0, 1.51633),
    (INF, 1.0, None),
    (INF, 50.0, 1.58267),  # 25
    (INF, 1.5, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5923479A/example-8")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:26], first=10))
print(json.dumps(out))

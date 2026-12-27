"""US9122045B2/example-4: fourteen-element zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = [  # d4, d9, d12, d14, d23, d27
    (1.138, 0.658, 0.515, 0.18, 0.018, -0.006573),
    (0.579, 0.544, 0.396, 0.591, 0.397, -0.009346),
    (0.348, 0.072, 0.552, 0.867, 0.665, -0.010459),
]


def rows(d4, d9, d12, d14, d23, d27):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 27."""
    return [
        (-3.404, 0.178, (1.491, 57.58)),
        (-13.512, 0.623, None),
        (-2.203, 0.066, (1.618, 63.33)),
        (2.067, d4, None),
        (8.858, 0.182, (1.804, 46.57)),
        (-5.544, 0.007, None),
        (2.664, 0.322, (1.7205, 34.71)),
        (-3.216, 0.062, (1.8, 29.84)),
        (58.639, d9, None),
        (3.217, 0.353, (1.618, 63.33)),
        (-1.569, 0.057, (1.5673, 42.82)),
        (3.697, d12, None),
        (2.022, 0.157, (1.804, 46.57)),
        (28.437, d14, None),
        (-2.739, 0.05, (1.6477, 33.79)),
        (1.222, 0.102, None),
        (-6.101, 0.106, (1.8044, 39.59)),
        (-1.811, 0.064, None),
        (-0.882, 0.055, (1.7552, 27.51)),
        (1.934, 0.307, (1.6968, 55.53)),
        (-1.348, 0.223, None),
        (16.067, 0.194, (1.8, 29.84)),
        (-2.383, d23, None),
        (2.27, 0.276, (1.497, 81.61)),
        (-3.244, 0.572, None),
        (INF, 1.035, (1.5163, 64.14)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table):
    lens = Optic("US9122045B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 1,
            conic=-0.53673 if i == 2 else 0.0,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", 0.1)  # only paraxial focal lengths
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for n, spaces in enumerate(POSITIONS, start=1):
    out[f"f_{n}"] = value(build(rows(*spaces)).paraxial.f2())
print(json.dumps(out))

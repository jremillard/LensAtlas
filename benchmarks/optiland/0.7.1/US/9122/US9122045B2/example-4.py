"""US9122045B2/example-4: fourteen-element zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

# Only position 1 has an F-number and a field in the patent. The others use F/4.
POSITIONS = [  # focal length, F-number, half field, d4, d9, d12, d14, d23, d27
    (1.0, 1.6, 26.0, 1.138, 0.658, 0.515, 0.18, 0.018, -0.006573),
    (1.37, 4.0, 0.0, 0.579, 0.544, 0.396, 0.591, 0.397, -0.009346),
    (1.7, 4.0, 0.0, 0.348, 0.072, 0.552, 0.867, 0.665, -0.010459),
]

ASPHERES = {  # K, then A3 to A16
    1: (
        -1.53673, 0.0, 3.0573e-01, 5.093e-01, -1.70481e00, 1.22061e00, 2.49676e00, -6.89944e00, 5.02017e00,
        5.0587e00, -1.14835e01, 4.99802e00, 4.12709e00, -4.7236e00, 1.31406e00,
    ),
    2: (
        170.33557, 0.0, 2.9874e-01, 5.2741e-01, -1.69981e00, -5.2628e-01, 1.41323e01, -3.68391e01, 3.38722e01,
        1.99925e01, -5.8689e01, 7.87608e00, 6.36347e01, -5.911e01, 1.68383e01,
    ),
}  # fmt: skip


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


def build(table, epd, angle):
    lens = Optic("US9122045B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {"surface_type": "odd_asphere", "conic": conic}
            extra["coefficients"] = [0.0, 0.0, *terms]  # starts with r^1
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 1,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for n, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    out[f"f_{n}"] = value(build(rows(*spaces), focal / f_number, angle).paraxial.f2())
print(json.dumps(out))

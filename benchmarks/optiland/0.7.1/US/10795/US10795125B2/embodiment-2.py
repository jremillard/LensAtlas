"""US10795125B2/embodiment-2: miniature camera lens, 7 elements, 4.07 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.07 / 1.78
HALF_FIELD = 40.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.324, None),  # 1: stop
    (2.082777974, 0.572, (1.5441, 56.12)),
    (6.648839675, 0.054, None),
    (4.019102889, 0.354, (1.651, 21.51)),
    (3.033817055, 0.505, None),  # 5
    (-4.799153045, 0.211, (1.8834, 22.41)),
    (-7.098663003, 0.036, None),
    (7.908680474, 0.432, (1.5441, 56.12)),
    (1357.103727, 0.536, None),
    (-36.08189156, 0.834, (1.5441, 56.12)),  # 10
    (-1.098781598, 0.031, None),
    (-5.971417006, 0.316, (1.7653, 26.15)),
    (-8.690601842, 0.283, None),
    (-7.120124664, 0.299, (1.5352, 56.12)),
    (1.258077613, 0.6, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.081047, 1.111e-02, 5.8337e-03, -1.8705e-03, 1.3042e-03, 1.638e-03, 4.5823e-04, -7.9966e-04),
    3: (-100.0, -6.5106e-03, 7.4136e-04, 4.6784e-03, -8.2149e-04, -3.8439e-03, -6.4408e-04, 1.3626e-03),
    4: (-23.253, -2.7458e-02, -6.1496e-03, 3.1441e-03, -3.5968e-03, 1.1207e-03, -1.4894e-04, 1.2439e-03),
    5: (-4.4612, -7.5581e-03, -1.4231e-02, -6.409e-04, -7.2906e-04, 3.9582e-04, -5.2884e-04, 2.7256e-03),
    6: (16.342, -5.0322e-03, -4.1639e-02, -2.3078e-02, 2.4598e-03, 6.2617e-03, -3.4411e-03, 3.4384e-03),
    7: (23.268, -8.2267e-03, -3.5702e-02, -4.9278e-03, 5.7174e-03, 4.0657e-03, 6.8119e-04, -1.8967e-03),
    8: (6.3891, -6.2551e-02, 1.0674e-02, 3.1093e-03, -4.5816e-04, -1.8187e-04, 7.1596e-05, -8.0823e-05),
    9: (100.0, -6.2324e-02, 2.8381e-03, -1.2425e-04, -9.9585e-04, -2.2969e-04, 1.667e-04, 1.3818e-04),
    10: (90.456, -3.0166e-02, 2.0485e-03, 1.8809e-03, -1.2229e-03, -1.3697e-04, 3.2664e-05, 9.7551e-06),
    11: (-3.8139, -5.504e-02, 1.8706e-02, -2.5358e-04, -1.9977e-04, -4.6124e-05, 2.7078e-06, -3.0116e-06),
    12: (2.3449, -1.279e-02, 1.8348e-04, 1.2005e-04, 1.0442e-05, 2.4873e-06, 5.9476e-07, -4.3562e-08),
    13: (-25.964, -1.0989e-02, 1.6525e-04, 3.4365e-05, 3.7142e-06, -7.8629e-07, -1.557e-08, 7.5075e-08),
    14: (1.6029, -5.4467e-03, 2.3319e-03, 1.3497e-05, -1.3699e-05, -7.4273e-07, 3.089e-09, 4.794e-09),
    15: (-7.1878, -2.0909e-02, 3.7736e-03, -4.6959e-04, 2.0774e-05, 8.4987e-07, -9.5615e-09, -6.9491e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795125B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

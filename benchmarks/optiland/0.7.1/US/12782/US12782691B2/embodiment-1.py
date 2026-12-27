"""US12782691B2/embodiment-1: miniature camera lens, 6 elements, 3.21 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.21 / 2.42
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.044, None),  # 1: stop
    (-322.243, 0.184, (1.5444, 55.81)),
    (3.681, 0.095, None),
    (2.402, 0.986, (1.661, 20.53)),
    (1.354, 0.039, None),  # 5
    (1.51, 0.604, (1.5444, 55.81)),
    (7.032, 0.173, None),
    (2.462, 2.652, (1.9, 40)),
    (INF, 0.169, None),
    (10.399, 0.21, (1.6499, 21.26)),  # 10
    (3.797, 0.026, None),
    (0.898, 0.373, (1.5444, 55.81)),
    (0.864, 0.394, None),
    (INF, 0.11, (1.52, 64.2)),
    (INF, 0.633, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-987.778, 4.2582e-01, -3.7978e-01, -5.4062e-01, 1.0486e+01, -5.2592e+01, 1.4861e+02, -2.4441e+02, 2.1764e+02, -8.0883e+01),
    3: (-32.2225, 4.9183e-01, -5.2882e-01, 1.5734e-02, 1.764e+01, -1.3517e+02, 5.5924e+02, -1.3301e+03, 1.7092e+03, -9.0483e+02),
    4: (-12.1463, -3.1389e-02, 2.1354e-01, -5.5413e+00, 5.2836e+01, -2.9399e+02, 1.011e+03, -2.1057e+03, 2.4297e+03, -1.1808e+03),
    5: (-6.00409, -2.2668e-01, 1.6897e+00, -9.2838e+00, 3.2879e+01, -7.8026e+01, 1.2147e+02, -1.177e+02, 6.4027e+01, -1.494e+01),
    6: (-11.3926, -1.574e-01, 1.6729e+00, -9.0755e+00, 3.0923e+01, -7.0197e+01, 1.0452e+02, -9.6366e+01, 4.9523e+01, -1.0827e+01),
    7: (-473.778, -3.5338e-01, 4.5118e-02, 1.2926e+00, -5.7488e+00, 1.3464e+01, -1.8752e+01, 1.5441e+01, -6.7584e+00, 1.1841e+00),
    8: (-21.9292, -4.5384e-02, -1.8074e-03, -3.4758e-02, 1.2001e-01, -1.8452e-01, 1.2221e-01, 3.0889e-02, -8.0657e-02, 2.8325e-02),
    10: (-219.468, 7.2779e-01, -1.5361e+00, 1.8759e+00, -1.6776e+00, 1.1443e+00, -5.7552e-01, 1.9597e-01, -3.9535e-02, 3.5281e-03),
    11: (3.17363, 8.9656e-01, -1.9349e+00, 2.1355e+00, -1.4947e+00, 6.9626e-01, -2.1863e-01, 4.5163e-02, -5.6074e-03, 3.1837e-04),
    12: (-1.77582, -1.2542e-01, -1.714e-03, -1.8904e-01, 4.0171e-01, -3.5191e-01, 1.6473e-01, -4.3022e-02, 5.9007e-03, -3.3032e-04),
    13: (-5.2986, 1.6219e-01, -5.1294e-01, 6.2323e-01, -4.5499e-01, 2.1275e-01, -6.4714e-02, 1.2485e-02, -1.3911e-03, 6.7989e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782691B2/embodiment-1")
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

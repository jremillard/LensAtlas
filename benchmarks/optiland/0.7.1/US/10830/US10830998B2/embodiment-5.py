"""US10830998B2/embodiment-5: miniature camera lens, 5 elements, 3.59 mm, f/2.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.59 / 2.11
HALF_FIELD = 38.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.858, 0.64, (1.5439, 56)),
    (-12.363, 0.105, None),
    (23.069, 0.259, (1.6613, 20.4)),
    (2.931, 0.529, None),  # 5
    (10.951, 1.476, (1.5439, 56)),
    (-1.408, 0.265, None),
    (-3.304, 0.315, (1.5346, 56.2)),
    (27.197, 0.279, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.07, (1.60176, 30.8)),
    (1.772, 0.58, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (-1.0352, 1.2555e-03, 9.1253e-03, 5.4693e-03, 1.4397e-03, -4.6586e-03, -6.4891e-03, -2.9798e-04, -1.6883e-04, -1.9191e-04, 8.5222e-05, -7.3846e-04, -7.057e-04, -5.7678e-04, -4.2859e-04, -2.6289e-04, -1.0202e-04, 4.3113e-05, 1.0386e-04),
    3: (0.0, 9.8404e-03, 1.6115e-03, -2.2877e-03, -6.0533e-03, -1.9543e-03, -6.1871e-04, -1.673e-04, -1.8798e-04, -3.662e-04, -3.0214e-04, -1.5132e-04, 1.0895e-04, -1.8852e-04, -9.6715e-05, -1.1108e-04, -2.3955e-04, -2.9323e-04, -3.6061e-04),
    4: (0.0, 1.0025e-02, 5.2423e-03, -7.5618e-03, 4.6171e-03, 1.1003e-02, 3.0957e-03, -1.5083e-05, -1.1172e-04, 1.3126e-04, 6.7497e-06, -4.6403e-05, -6.8858e-05, 4.2163e-04, 5.8052e-05, -7.247e-05, 3.3041e-04, 1.2462e-04, 2.643e-04),
    5: (1.2138, 6.4116e-03, 7.7928e-03, 5.9899e-03, 7.2929e-03, 3.6364e-03, 6.8461e-03, 1.1708e-04, 3.8267e-04, 2.9492e-04, 3.8121e-04, 4.1957e-04, 3.3355e-04, 3.649e-04, 2.8199e-04, 7.7989e-05, -1.6247e-05, -6.6759e-05, -2.4912e-04),
    6: (0.0, -3.3159e-03, -5.9908e-03, -2.0547e-03, 2.9918e-03, -4.1962e-05, 1.0106e-03, 1.2229e-04, 6.9102e-05, 5.5086e-05, 3.7232e-05, 2.1207e-05, 1.219e-05, 8.6332e-06, 4.9223e-06, 3.0357e-06, -5.2475e-08, -2.2971e-07, -1.4391e-06),
    7: (-2.9056, -1.1513e-02, -1.2029e-03, -1.063e-02, -4.9489e-03, 7.0667e-03, 5.0867e-04, 5.549e-05, 3.2128e-05, 1.9538e-05, 1.4351e-05, 9.1808e-06, 4.8947e-06, 2.4366e-06, 1.4347e-06, 8.4321e-07, 4.6426e-07, 2.5079e-07, 1.299e-07),
    8: (0.0, 4.4059e-03, -1.8419e-02, -1.2815e-02, -2.7765e-03, 3.0009e-03, -7.2185e-05, 1.791e-04, 8.3104e-05, 2.7672e-05, 9.475e-06, 5.3922e-06, 1.2494e-06, 8.7008e-07, -1.9483e-08, 1.2161e-08, -6.4807e-08, -1.5336e-08, 5.1279e-08),
    9: (-18.999, 5.9383e-02, -1.2483e-02, -8.0904e-03, -2.1494e-03, 1.7722e-03, -1.747e-04, 8.5927e-06, 2.0063e-06, -1.22e-07, -1.6869e-07, -8.4002e-08, -4.0785e-08, -1.158e-08, -6.3157e-09, -1.7613e-09, -7.4214e-10, -2.4992e-10, -9.2374e-11),
    12: (-7.1401, -4.0124e-02, -7.0125e-03, 5.3673e-03, 6.7972e-04, -1.9758e-03, 4.6968e-04, 2.7256e-06, 1.0497e-06, 4.2839e-07, 5.423e-08, 1.8862e-08, -9.6992e-10, -9.7301e-10, -8.5302e-10, -3.3559e-10, -1.1315e-10, -4.0619e-11, -1.1259e-11),
}  # fmt: skip

ELEMENTS = {5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10830998B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

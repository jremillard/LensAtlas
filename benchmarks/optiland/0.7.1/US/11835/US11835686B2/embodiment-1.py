"""US11835686B2/embodiment-1: miniature camera lens, 8 elements, 5.19 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.19 / 1.4
HALF_FIELD = 40.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6807, None),  # 1: stop
    (3.1025, 0.8482, (1.546, 56.11)),
    (-179.6535, 0.0334, None),
    (2.125, 0.2431, (1.678, 19.25)),
    (1.5833, 0.7759, None),  # 5
    (-66.6796, 0.4634, (1.546, 56.11)),
    (35.4428, 0.1261, None),
    (7.8578, 0.6256, (1.546, 56.11)),
    (-11.61, 0.4589, None),
    (-1.0452, 0.2165, (1.678, 19.25)),  # 10
    (-1.3293, 0.03, None),
    (4.9963, 0.4465, (1.557, 45.78)),
    (2.7814, 0.0525, None),
    (1.7895, 0.5966, (1.546, 56.11)),
    (-8.4446, 0.73, None),  # 15
    (-2.6032, 0.45, (1.546, 56.11)),
    (13.2773, 0.0874, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 5.8613e-03, 4.6792e-04, -1.3152e-03, 1.354e-03, -5.8068e-04, 1.3488e-04, -1.7196e-05, 1.8982e-06, -2.1444e-07),
    3: (0.0, 2.4637e-02, -1.6377e-02, 1.1404e-02, -5.9757e-03, 2.0447e-03, -3.9541e-04, 3.1895e-05, 0.0, 0.0),
    4: (-0.0449, -6.6907e-02, 2.8834e-02, -3.496e-02, 3.3529e-02, -2.2308e-02, 9.1498e-03, -2.0746e-03, 1.991e-04, 0.0),
    5: (-0.0184, -1.0554e-01, 5.0777e-02, -6.911e-02, 8.1554e-02, -7.8099e-02, 5.157e-02, -2.1923e-02, 5.3576e-03, -5.7825e-04),
    6: (0.0, -2.0634e-02, 1.6589e-02, -3.712e-02, 5.488e-02, -6.0094e-02, 4.3872e-02, -1.9971e-02, 5.0603e-03, -5.4408e-04),
    7: (0.0, -8.2437e-02, 3.3333e-02, -4.3312e-02, 4.8003e-02, -3.9095e-02, 2.2305e-02, -8.271e-03, 1.7417e-03, -1.5484e-04),
    8: (-0.8346, -8.0561e-02, 1.8051e-02, -4.031e-02, 5.3323e-02, -4.7508e-02, 2.8951e-02, -1.1174e-02, 2.3904e-03, -2.1109e-04),
    9: (0.0, -1.888e-02, -2.6689e-02, 2.9206e-02, -3.0489e-02, 2.2224e-02, -1.0425e-02, 2.9925e-03, -4.7802e-04, 3.2586e-05),
    10: (-1.0087, 2.1739e-01, -2.2943e-01, 2.1925e-01, -1.4616e-01, 6.5013e-02, -1.8637e-02, 3.2973e-03, -3.2761e-04, 1.3985e-05),
    11: (-1.0221, 1.4748e-01, -1.634e-01, 1.5746e-01, -1.0196e-01, 4.358e-02, -1.1981e-02, 2.0289e-03, -1.9201e-04, 7.7501e-06),
    12: (-0.9945, -2.5554e-02, -1.4135e-02, 2.0518e-02, -1.2255e-02, 3.9455e-03, -7.2828e-04, 7.6293e-05, -4.143e-06, 8.7896e-08),
    13: (-0.0952, -1.2354e-01, -4.7902e-03, 2.8083e-02, -1.5246e-02, 4.2064e-03, -6.5426e-04, 5.6748e-05, -2.4778e-06, 3.9139e-08),
    14: (-0.9841, -8.854e-02, 1.7091e-02, 5.8937e-03, -7.6989e-03, 2.7284e-03, -4.7708e-04, 4.533e-05, -2.2488e-06, 4.5774e-08),
    15: (3.7052, 5.8545e-02, -5.6112e-03, -4.5185e-03, 2.6817e-04, 4.3787e-04, -1.2324e-04, 1.4533e-05, -8.2839e-07, 1.8789e-08),
    16: (-0.8698, -2.9905e-03, -2.2576e-03, 2.2154e-03, -2.1464e-04, -4.3979e-05, 1.1567e-05, -1.0757e-06, 4.7289e-08, -8.2468e-10),
    17: (0.0, -1.6434e-02, 2.6858e-03, -4.1328e-04, 9.4615e-05, -1.8914e-05, 2.2005e-06, -1.3945e-07, 4.5149e-09, -5.878e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11835686B2/embodiment-1")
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

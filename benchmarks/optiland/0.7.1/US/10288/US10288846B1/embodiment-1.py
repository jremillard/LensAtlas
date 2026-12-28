"""US10288846B1/embodiment-1: miniature camera lens, 7 elements, 3.878 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.878 / 2.15
HALF_FIELD = 37.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.832, 0.245, (1.6509, 21.52)),
    (1.292, 0.101, None),
    (2.039, 0.428, (1.5352, 56.09)),
    (14.721, 0.06, None),  # 5
    (5.857, 0.42, (1.713, 53.94)),
    (42.427, 0.592, None),
    (5.53, 0.35, (1.6509, 21.52)),
    (4.571, 0.619, None),
    (-4.283, 0.51, (1.713, 53.94)),  # 10
    (-1.134, 0.03, None),
    (29.427, 0.354, (1.5346, 56.07)),
    (2.105, 0.03, None),
    (1.654, 0.245, (1.6509, 21.52)),
    (0.942, 0.728, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.8755, -5.22e-02, 2.7069e-02, -6.5489e-03, -4.0455e-02, 4.2687e-02, -1.0043e-02, -1.2158e-03),
    3: (-4.2404, -1.1718e-02, -1.3591e-02, 1.7403e-03, -4.6742e-03, -1.4881e-02, 1.2859e-02, 3.2499e-03),
    4: (-2.1256, -4.7079e-02, 2.4533e-02, 6.6681e-03, -2.4237e-02, -1.508e-03, 5.8868e-03, -9.8693e-04),
    5: (0.0, -4.2538e-02, 4.0933e-02, -1.4897e-04, 1.6052e-02, -7.7754e-03, -1.1321e-02, 1.6596e-04),
    6: (0.0, -3.4461e-02, 2.4095e-02, 8.4711e-03, -1.5395e-03, -1.5328e-03, -7.37e-05, -6.3566e-04),
    7: (0.0, -4.9934e-02, 1.1016e-02, -9.5356e-03, 3.9363e-03, 1.4596e-03, 6.345e-04, -1.7965e-04),
    8: (0.0, -1.1643e-01, 1.2008e-02, -8.1005e-03, 8.7077e-03, -2.2262e-03, 2.5397e-05, 7.1124e-05),
    9: (0.0, -9.9764e-02, 1.6461e-02, -3.474e-03, 1.4666e-03, 1.0141e-03, -4.0699e-04, -4.6574e-05),
    10: (5.8082, -3.4312e-03, 2.1333e-02, -4.7301e-03, 4.0359e-04, 5.7554e-05, 4.4874e-05, -2.3807e-05),
    11: (-4.8795, -5.1118e-02, 3.6064e-02, -3.633e-03, -4.9979e-04, -1.2812e-07, 2.2118e-05, -2.7175e-06),
    12: (0.0, -1.767e-02, 1.9786e-03, -1.1986e-04, -7.6706e-06, -2.4752e-05, 1.3505e-05, -1.5916e-06),
    13: (-16.135, -6.1088e-03, -3.0386e-03, 1.9682e-04, 1.4067e-05, -9.9897e-06, 2.2876e-07, 4.3772e-08),
    14: (-6.0356, -2.8656e-02, 4.9228e-04, 2.8051e-04, -2.6248e-06, -9.9604e-07, -3.8887e-07, 2.373e-08),
    15: (-4.4397, -3.4973e-02, 4.6824e-03, -2.8135e-04, 7.5298e-06, 9.5466e-07, -1.7024e-07, -1.5473e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288846B1/embodiment-1")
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

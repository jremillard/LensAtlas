"""US12687701B2/embodiment-4: wide-angle lens, 7 elements, 5.326 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.326 / 1.65
HALF_FIELD = 55.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -7.457, None),  # 1: stop
    (-22.268, 0.608, (1.7738, 47.17)),
    (9.873, 2.293, None),
    (-8.701, 4.743, (1.497, 81.59)),
    (-7.87, 0.113, None),  # 5
    (10.088, 1.236, (1.6131, 60.61)),
    (-19.402, 3.861, None),
    (9.613, 2.188, (1.497, 81.59)),
    (-7.0, 0.0, None),
    (-7.0, 0.359, (1.7283, 28.31)),  # 10
    (19.0, 0.766, None),
    (12.925, 3.8, (1.5831, 59.46)),
    (-3.718, 0.077, None),
    (1.935, 0.349, (1.8514, 40.07)),
    (1.342, 2.214, None),  # 15
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-271.92, 6.926e-03, -1.0232e-03, 9.1912e-05, -5.5738e-06, 2.0963e-07, -4.1211e-09, 2.839e-11),
    3: (-0.64343, 1.0645e-02, -9.3412e-04, -3.0629e-05, 2.2082e-05, -2.9537e-06, 1.8306e-07, -4.463e-09),
    12: (5.2736, 8.0103e-04, -3.1745e-05, 6.1228e-06, -3.8238e-07, 4.6893e-09, 2.9269e-10, -8.8562e-12),
    13: (-17.724, -2.5498e-04, 2.3686e-04, -3.1754e-06, 2.1222e-07, -1.3147e-08, 7.144e-11, 2.2249e-12),
    14: (-3.2658, -8.6377e-03, 7.0067e-04, -3.6621e-05, 1.6002e-06, -5.0348e-08, 6.764e-10, -4.8045e-13),
    15: (-2.806, -7.0854e-03, 5.7252e-04, -3.2595e-05, 1.4011e-06, -3.8503e-08, 2.9401e-10, 4.8272e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687701B2/embodiment-4")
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

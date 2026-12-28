"""US12782692B2/table-17: wide-angle lens, 6 elements, 2.269 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.269 / 2.26
HALF_FIELD = 83.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -3.116, None),  # 1: stop
    (14.56, 0.647, (1.5362, 55.62)),
    (1.776, 0.806, None),
    (12.541, 0.39, (1.6613, 20.37)),
    (8.575, 1.345, None),  # 5
    (36.471, 1.597, (1.7292, 54.67)),
    (-3.143, 1.102, None),
    (5.415, 1.516, (1.5362, 55.62)),
    (-3.753, 0.005, None),
    (-3.753, 0.506, (1.6613, 20.37)),  # 10
    (79.71, 1.014, None),
    (2.032, 0.825, (1.5362, 55.62)),
    (3.587, 0.494, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.049, None),  # 15
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.545, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (12.1843, 4.9538e-02, -3.1834e-02, 9.9545e-03, -1.8999e-03, 2.3537e-04, -1.9053e-05, 9.7372e-07, -2.8523e-08, 3.6484e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.371834, 8.4813e-02, -1.5179e-02, -8.6913e-02, 1.0499e-01, -7.1355e-02, 3.2276e-02, -9.1674e-03, 1.4306e-03, -9.2367e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-11.6012, 6.6858e-02, -1.074e-02, -4.7781e-02, 8.9083e-02, -8.8323e-02, 5.8249e-02, -2.5646e-02, 7.0099e-03, -1.0577e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (3.87118, 6.4872e-02, 1.2099e-02, -7.4385e-02, 1.4355e-01, -1.4889e-01, 1.0175e-01, -4.6749e-02, 1.264e-02, -1.4625e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-23.4985, 1.5664e-02, -3.2755e-03, 1.2633e-04, 1.0295e-03, -8.4802e-04, 3.4571e-04, -7.9446e-05, 9.8293e-06, -5.0962e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-2.7069, -1.0196e-01, 4.827e-02, 4.4849e-03, -2.0685e-02, 1.2146e-02, -3.5902e-03, 5.9962e-04, -5.4508e-05, 2.1328e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-2.7069, -1.0196e-01, 4.827e-02, 4.4849e-03, -2.0685e-02, 1.2146e-02, -3.5902e-03, 5.9962e-04, -5.4508e-05, 2.1328e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-44.5038, -5.7512e-02, 3.4163e-02, -1.3455e-02, 3.8863e-03, -8.6115e-04, 1.4594e-04, -1.7226e-05, 1.2136e-06, -3.7653e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-8.74489, 4.8839e-02, -6.6597e-02, 4.2159e-02, -1.7554e-02, 4.7179e-03, -7.2317e-04, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7876e-09, -1.2226e-09, 7.6317e-11, -1.6102e-12),
    13: (-4.32902, 2.1411e-03, -4.7178e-03, -4.9261e-03, 8.3461e-03, -5.6242e-03, 2.3082e-03, -6.4172e-04, 1.2579e-04, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782692B2/table-17")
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

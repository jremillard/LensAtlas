"""US12372746B2/embodiment-8: wide-angle lens, 5 elements, 2.22 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.22 / 2.38
HALF_FIELD = 52.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.4302, 0.245, (1.544, 56)),  # 1
    (2.8198, 0.046, None),
    (INF, 0.172, None),  # 3: stop
    (20.2461, 0.339, (1.562, 44.6)),
    (-2.1387, 0.294, None),  # 5
    (-0.8262, 0.162, (1.697, 16.3)),
    (-0.8229, -0.159, None),
    (INF, 0.194, None),
    (-1.8481, 0.315, (1.544, 56)),
    (-24.66, 0.17, None),  # 10
    (0.7083, 0.5, (1.587, 28.3)),
    (0.6695, 0.44, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (2.67931, -2.54248745e-01, 3.16129438e-01, -4.94196276e+00, 1.62440065e+01, -3.42359534e+01, 2.61054492e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (14.1577, -2.33427091e-01, -3.29196208e-01, -4.89044686e+00, 3.6278347e+01, -1.49534324e+02, 2.34171911e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -3.0892329e-01, -3.90959303e-01, -5.85362368e+00, 2.94575375e+01, -1.11675034e+02, 1.39800607e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (6.75304, -3.52835861e-01, -3.01034789e-01, -1.87781824e+00, 2.90288772e+00, 2.21310878e+00, -6.84770674e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.875717, -1.58097073e+00, 1.10109171e+01, -8.47483617e+01, 3.92182213e+02, -9.71586232e+02, 1.3125256e+03, -9.0547946e+02, 2.41572679e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.71493, 1.31427584e+00, -1.4025246e+01, 5.32559776e+01, -1.42385045e+02, 3.55624489e+02, -7.01067725e+02, 8.75506523e+02, -5.9768696e+02, 1.70567938e+02, 0.0, 0.0, 0.0, 0.0),
    9: (-58.1966, 3.7128583e+00, -2.23259482e+01, 8.91635032e+01, -2.58126447e+02, 5.4026144e+02, -8.07777664e+02, 8.47710178e+02, -6.06626266e+02, 2.8070523e+02, -7.54273865e+01, 8.90857671e+00, 0.0, 0.0),
    10: (2.16797, -1.05866696e+00, 1.29074697e+01, -5.82794479e+01, 1.60126778e+02, -3.06551724e+02, 4.31307703e+02, -4.54607305e+02, 3.58507948e+02, -2.08014092e+02, 8.59037295e+01, -2.3815224e+01, 3.96127294e+00, -2.98050582e-01),
    11: (-4.94097, -7.954963e-01, 2.96998081e+00, -9.28925613e+00, 2.09991705e+01, -3.40387713e+01, 3.89317981e+01, -3.1055783e+01, 1.70620769e+01, -6.3042166e+00, 1.4923187e+00, -2.04059801e-01, 1.22394169e-02, 0.0),
    12: (-2.47488, -7.93052672e-01, 1.92488708e+00, -3.54656627e+00, 4.71477147e+00, -4.52949314e+00, 3.15141038e+00, -1.58872673e+00, 5.78039359e-01, -1.49937254e-01, 2.70106088e-02, -3.20997511e-03, 2.26293818e-04, -7.16901538e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372746B2/embodiment-8")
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

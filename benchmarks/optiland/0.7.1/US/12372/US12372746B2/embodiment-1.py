"""US12372746B2/embodiment-1: wide-angle lens, 5 elements, 2.26 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.26 / 2.38
HALF_FIELD = 52.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.027, None),  # 1: stop
    (1.8788, 0.24, (1.603, 65.5)),
    (5.5901, 0.167, None),
    (-35.9038, 0.37, (1.544, 56)),
    (-1.8924, 0.264, None),  # 5
    (-0.8992, 0.166, (1.669, 19.5)),
    (-1.3028, -0.158, None),
    (INF, 0.194, None),
    (-10.4295, 0.284, (1.562, 44.6)),
    (9.0909, 0.165, None),  # 10
    (0.5957, 0.436, (1.566, 37.4)),
    (0.6225, 0.466, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.371, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (1.4217, -2.31229984e-01, -2.19141082e-01, -9.77535816e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-19.6601, -3.1829233e-01, -6.83444025e-01, -2.62296509e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (90.0, -2.88528245e-01, -1.91903609e+00, 1.174283e+01, -7.21244679e+01, 2.08232502e+02, -2.42532613e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.8408, -3.47811328e-01, -6.07408092e-01, 1.42313841e+00, -8.63058687e+00, 2.49180268e+01, -2.75383787e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.884939, -1.49383181e+00, 8.95590046e+00, -5.77771496e+01, 2.47651683e+02, -5.92391565e+02, 7.75081442e+02, -5.0243225e+02, 1.17490865e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.95634, 7.47490015e-01, -8.29545876e+00, 2.07804618e+01, -1.97746696e-01, -1.00695912e+02, 2.48389144e+02, -3.13732268e+02, 2.19292808e+02, -6.64163597e+01, 0.0, 0.0, 0.0, 0.0),
    9: (9.86897, 3.20366288e+00, -1.77339502e+01, 6.93509661e+01, -2.04891752e+02, 4.41669138e+02, -6.75681047e+02, 7.16657473e+02, -5.10917645e+02, 2.31722519e+02, -5.9846592e+01, 6.62360318e+00, 0.0, 0.0),
    10: (-90.0, -1.21735543e+00, 1.46785773e+01, -6.43956492e+01, 1.6480646e+02, -2.80016275e+02, 3.32105738e+02, -2.80139844e+02, 1.67775603e+02, -6.98072177e+01, 1.91919919e+01, -3.13394971e+00, 2.299953e-01, 0.0),
    11: (-4.22621, -6.71774372e-01, 1.8169126e+00, -5.335034e+00, 1.29910755e+01, -2.46431548e+01, 3.39280683e+01, -3.26765095e+01, 2.16233026e+01, -9.60702571e+00, 2.7341298e+00, -4.49894263e-01, 3.25204611e-02, 0.0),
    12: (-2.3858, -7.72130515e-01, 1.61165773e+00, -2.72963777e+00, 3.49328606e+00, -3.38150221e+00, 2.47270029e+00, -1.35526161e+00, 5.49678374e-01, -1.61909982e-01, 3.36177896e-02, -4.66748766e-03, 3.89632467e-04, -1.4818835e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372746B2/embodiment-1")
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

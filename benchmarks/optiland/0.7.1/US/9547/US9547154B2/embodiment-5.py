"""US9547154B2/embodiment-5: miniature camera lens, 4 elements, 2.344 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.344 / 2.05
HALF_FIELD = 44.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.791162158, 0.525, (1.544, 56.09)),
    (-27.29469639, 0.001, None),
    (INF, 0.24, None),
    (192.2396163, 0.216, (1.642, 22.46)),  # 5
    (6.953278033, 0.193, None),
    (-0.913380109, 0.451, (1.546, 54.48)),
    (-0.681500067, 0.025, None),
    (1.369493694, 0.522, (1.544, 56.09)),
    (0.867955184, 0.278, None),  # 10
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.41502, 4.70029e-01, -2.683426e+00, 1.389267e+01, -5.256507e+01, 1.075951e+02, -9.322212e+01, 0.0, 0.0, 0.0),
    3: (-0.000002687513, -3.732708e-01, -1.998799e-01, 4.282276e-01, -4.690586e+00, 1.398585e+01, -1.408746e+01, 0.0, 0.0, 0.0),
    5: (-0.03678229, -9.826101e-01, 3.226924e+00, -2.577515e+01, 7.47824e+01, -8.865238e+01, 3.660682e+01, 0.0, 0.0, 0.0),
    6: (-90.0, -3.445585e-01, 1.102678e+00, -3.424785e+00, 3.549108e+00, -2.747822e-01, -9.260552e-01, 0.0, 0.0, 0.0),
    7: (-0.1332714, 7.235676e-01, -1.43886e+00, 1.360767e+01, -4.606272e+01, 7.360258e+01, -5.702299e+01, 1.753693e+01, 0.0, 0.0),
    8: (-3.65862, -8.232659e-01, 1.198598e+00, 2.281161e+00, -1.926093e+01, 5.804735e+01, -9.340076e+01, 8.549761e+01, -4.209504e+01, 8.614764e+00),
    9: (-0.1314189, -4.761457e-01, 3.201405e-01, -2.647136e-01, 1.281055e-01, -3.56612e-03, -2.900744e-02, 5.858937e-03, 5.235025e-03, -1.882416e-03),
    10: (-4.161514, -2.784669e-01, 3.95055e-01, -5.603426e-01, 5.891637e-01, -4.285164e-01, 2.060858e-01, -6.204344e-02, 1.053173e-02, -7.669237e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9547154B2/embodiment-5")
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

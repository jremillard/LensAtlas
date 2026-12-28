"""US9547154B2/embodiment-3: miniature camera lens, 4 elements, 2.354 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.354 / 1.8
HALF_FIELD = 44.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.986765609, 0.68, (1.544, 56.09)),
    (-13.40015807, 0.001, None),
    (INF, 0.241, None),
    (-13.01452693, 0.215, (1.642, 22.46)),  # 5
    (14.18207262, 0.161, None),
    (-0.8587634, 0.489, (1.544, 56.09)),
    (-0.636720641, 0.025, None),
    (1.326929379, 0.505, (1.544, 56.09)),
    (0.810330303, 0.328, None),  # 10
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.69835, 3.443483e-01, -1.379554e+00, 5.339244e+00, -1.6528e+01, 2.928238e+01, -2.269702e+00, 0.0, 0.0, 0.0),
    3: (-1.0231, -4.339406e-01, 7.417974e-01, -4.2634e+00, 1.105245e+01, -1.397816e+01, 6.365437e+00, 0.0, 0.0, 0.0),
    5: (-0.7599347, -1.074319e+00, 2.091521e+00, -1.998596e+01, 6.734218e+01, -9.254723e+01, 4.572555e+01, 0.0, 0.0, 0.0),
    6: (-89.04065, -3.676701e-01, 9.884165e-01, -4.427655e+00, 8.030609e+00, -6.142826e+00, 1.623563e+00, 0.0, 0.0, 0.0),
    7: (-0.3275003, 8.314431e-01, 1.11126e+00, -4.256519e+00, 1.956255e+00, 6.657354e+00, -8.68168e+00, 3.135416e+00, 0.0, 0.0),
    8: (-3.322399, -4.715007e-01, -4.325835e-01, 9.872267e+00, -4.496641e+01, 1.122459e+02, -1.664824e+02, 1.458519e+02, -6.931591e+01, 1.370263e+01),
    9: (-0.234843, -2.458901e-01, -1.216824e-01, 2.401647e-01, -3.358441e-02, -3.586247e-01, 4.858174e-01, -2.949679e-01, 8.884417e-02, -1.08012e-02),
    10: (-6.195413, -5.171263e-03, -1.343401e-01, 1.477699e-01, -6.426788e-02, -1.849741e-02, 3.434063e-02, -1.600035e-02, 3.377881e-03, -2.772887e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9547154B2/embodiment-3")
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

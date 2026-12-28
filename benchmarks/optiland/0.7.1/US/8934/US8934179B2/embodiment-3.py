"""US8934179B2/embodiment-3: miniature camera lens, 5 elements, 4.142 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.142 / 2.2
HALF_FIELD = 34.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.872, 0.591, (1.535, 56.16)),
    (-5.548, 0.047, None),
    (6.355, 0.276, (1.635, 23.91)),
    (1.71, 0.458, None),  # 5
    (8.5, 0.392, (1.535, 56.16)),
    (9.6, 0.338, None),
    (7.528, 0.523, (1.535, 56.16)),
    (736.753, 0.248, None),
    (1.973, 0.848, (1.535, 56.16)),  # 10
    (1.509, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.217, 3.626e-02, -2.837e-02, 3.465e-02, -3.54e-02, 0.0, 0.0, 0.0),
    3: (0.0, 1.141e-01, -1.313e-01, 4.347e-02, -1.263e-02, 0.0, 0.0, 0.0),
    4: (0.0, 2.186e-02, 5.007e-02, -1.746e-01, 1.461e-01, -3.23e-02, 0.0, 0.0),
    5: (-0.9585, -9.693e-02, 2.423e-01, -3.158e-01, 2.226e-01, -5.368e-02, 0.0, 0.0),
    6: (0.0, -1.324e-01, 5.992e-02, 3.496e-03, -3.148e-02, 5.376e-02, -1.885e-02, 0.0),
    7: (-259.4, -1.128e-01, -1.993e-02, 7.347e-03, 2.043e-02, 0.0, 0.0, 0.0),
    8: (-36.8, 5.806e-02, -6.128e-02, -2.306e-02, 1.553e-02, 4.864e-03, -2.728e-03, 0.0),
    9: (0.0, -4.213e-02, 1.01e-01, -1.037e-01, 4.024e-02, -5.715e-03, 0.0, 0.0),
    10: (0.0, -2.636e-01, 8.066e-02, -1.206e-02, -3.81e-03, 9.779e-04, 0.0, 0.0),
    11: (-2.505, -1.306e-01, 4.791e-02, -1.38e-02, 2.514e-03, -2.677e-04, 8.035e-06, 7.957e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8934179B2/embodiment-3")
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

"""US12782692B2/table-9: wide-angle lens, 6 elements, 2.661 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.661 / 2.26
HALF_FIELD = 73.605

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -3.116, None),  # 1: stop
    (15.32, 0.645, (1.5362, 55.62)),
    (1.747, 0.807, None),
    (8.723, 0.343, (1.6613, 20.37)),
    (8.352, 1.383, None),  # 5
    (160.603, 1.593, (1.7241, 45.53)),
    (-2.925, 0.909, None),
    (6.898, 2.212, (1.5362, 55.62)),
    (-2.717, 0.005, None),
    (-2.717, 1.103, (1.6613, 20.37)),  # 10
    (11.565, 0.784, None),
    (2.011, 0.871, (1.5362, 55.62)),
    (4.934, 0.498, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.054, None),  # 15
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.644, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (10.6617, 4.9304e-02, -3.1854e-02, 9.9537e-03, -1.8999e-03, 2.3537e-04, -1.9053e-05, 9.7373e-07, -2.8547e-08, 3.6476e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.393023, 8.643e-02, -1.6031e-02, -8.7061e-02, 1.0497e-01, -7.1357e-02, 3.2278e-02, -9.1671e-03, 1.4306e-03, -9.2359e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-24.3138, 6.6436e-02, -1.063e-02, -4.7817e-02, 8.9066e-02, -8.8324e-02, 5.8249e-02, -2.5647e-02, 7.0099e-03, -1.0576e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.42111, 6.245e-02, 1.0201e-02, -7.4164e-02, 1.4348e-01, -1.4891e-01, 1.0184e-01, -4.6738e-02, 1.265e-02, -1.4651e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-36.0384, 1.4205e-02, -3.5111e-03, 1.2484e-04, 1.0325e-03, -8.4726e-04, 3.4578e-04, -7.9454e-05, 9.8228e-06, -5.1162e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-6.11917, -1.0007e-01, 4.8169e-02, 4.4387e-03, -2.0688e-02, 1.2145e-02, -3.5905e-03, 5.9957e-04, -5.4513e-05, 2.1319e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-6.11917, -1.0007e-01, 4.8169e-02, 4.4387e-03, -2.0688e-02, 1.2145e-02, -3.5905e-03, 5.9957e-04, -5.4513e-05, 2.1319e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-36.0522, -5.7242e-02, 3.4168e-02, -1.3455e-02, 3.8863e-03, -8.6115e-04, 1.4594e-04, -1.7227e-05, 1.2135e-06, -3.7674e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-8.61973, 4.9034e-02, -6.6523e-02, 4.2163e-02, -1.7554e-02, 4.7178e-03, -7.2317e-04, 2.3411e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7877e-09, -1.2226e-09, 7.6317e-11, -1.6104e-12),
    13: (-4.57527, 1.0625e-03, -4.8594e-03, -4.931e-03, 8.3461e-03, -5.6241e-03, 2.3082e-03, -6.4172e-04, 1.2579e-04, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782692B2/table-9")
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

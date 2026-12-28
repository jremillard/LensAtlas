"""US12078784B2/example-6: wide-angle lens, 5 elements, 2.2 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.2 / 2.29
HALF_FIELD = 52.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (-15.289, 0.283, (1.55, 56.1)),  # 1
    (9.5185, 0.7513, None),
    (INF, 0.0965, None),  # 3: stop
    (3.3731, 0.5746, (1.55, 56.1)),
    (-3.872, 0.2095, None),  # 5
    (2.1206, 0.2607, (1.67, 20.3)),
    (2.0833, 0.2011, None),
    (100.0, 1.2697, (1.55, 56.1)),
    (-0.943, 0.028, None),
    (4.8533, 0.6908, (1.67, 20.3)),  # 10
    (0.8332, 0.4774, None),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.1249, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-77.9496, 2.5565e-01, -2.2694e-01, 3.6869e-01, -5.8253e-01, 7.435e-01, -6.627e-01, 3.7889e-01, -1.2379e-01, 1.7274e-02),
    2: (-71.1466, 3.5861e-01, -3.4485e-01, 1.2914e+00, -4.3584e+00, 1.108e+01, -1.8395e+01, 1.8914e+01, -1.0813e+01, 2.5867e+00),
    4: (-23.8633, 3.6207e-02, -4.5606e-02, -1.6571e+00, 1.3995e+01, -7.622e+01, 2.6116e+02, -5.739e+02, 7.4094e+02, -4.3849e+02),
    5: (19.3888, -2.2734e-01, 4.8309e-02, 9.1362e-01, -5.8132e+00, 1.6783e+01, -2.6484e+01, 1.872e+01, 2.9346e-01, -5.608e+00),
    6: (-2.8034, -2.7098e-01, -2.7603e-01, 1.3846e+00, -3.7471e+00, 5.6403e+00, -3.5406e+00, -1.4157e+00, 3.2719e+00, -1.3557e+00),
    7: (-3.3657, -3.345e-02, -7.0011e-01, 2.5321e+00, -5.7414e+00, 8.7464e+00, -8.7561e+00, 5.5067e+00, -1.9655e+00, 3.0127e-01),
    8: (-99.0, 1.2815e-01, -4.0869e-01, 1.0344e+00, -1.5358e+00, 1.3814e+00, -7.483e-01, 2.2261e-01, -2.5265e-02, -1.338e-03),
    9: (-1.1647, 1.8195e-01, -3.3287e-01, 5.8238e-01, -6.7813e-01, 4.978e-01, -1.9483e-01, 1.6719e-02, 1.3076e-02, -3.187e-03),
    10: (-19.6386, -2.7518e-01, 6.33e-02, -4.4037e-03, 2.6523e-01, -6.5728e-01, 6.9811e-01, -3.9502e-01, 1.1618e-01, -1.3894e-02),
    11: (-3.8583, -1.9266e-01, 1.6868e-01, -1.0477e-01, 4.507e-02, -1.3342e-02, 2.6601e-03, -3.4179e-04, 2.5554e-05, -8.4344e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078784B2/example-6")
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

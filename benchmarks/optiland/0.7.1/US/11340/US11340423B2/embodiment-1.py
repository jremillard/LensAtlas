"""US11340423B2/embodiment-1: miniature camera lens, 6 elements, 4.253 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.253 / 1.89
HALF_FIELD = 38.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1: stop
    (1.7, 0.671, (1.5439, 55.95)),
    (8.514, 0.12, None),
    (4.521, 0.22, (1.6713, 19.24)),
    (2.598, 0.307, None),  # 5
    (9.731, 0.346, (1.5439, 55.95)),
    (11.548, 0.089, None),
    (-17.367, 0.362, (1.6713, 19.24)),
    (143.637, 0.301, None),
    (48.546, 0.461, (1.5439, 55.95)),  # 10
    (-1.646, 0.52, None),
    (-4.16, 0.275, (1.5352, 56.12)),
    (2.286, 0.625, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.01768, 3.9943e-04, -2.8716e-03, 1.8204e-03, 2.7361e-02, -7.0247e-02, 6.8277e-02, -2.2563e-02, -3.0023e-03, 2.1553e-03),
    3: (26.669, -9.1962e-02, 1.4314e-01, -1.3002e-01, 6.9923e-02, -2.274e-02, 8.0862e-03, -2.8591e-03, -6.1238e-04, -5.6559e-04),
    4: (3.3987, -2.2183e-01, 3.1275e-01, -1.3069e-01, -4.6951e-01, 1.3179e+00, -1.7957e+00, 1.4122e+00, -5.9958e-01, 1.0332e-01),
    5: (-6.2283, -1.4305e-01, 2.3808e-01, -1.7924e-01, -2.2392e-02, 1.2903e-01, -2.2331e-02, -5.1564e-02, -4.591e-02, 6.112e-02),
    6: (-424.44, -3.7333e-02, -3.9346e-01, 1.892e+00, -6.3529e+00, 1.3004e+01, -1.6735e+01, 1.3265e+01, -5.9812e+00, 1.1865e+00),
    7: (-7.562, -2.4238e-01, -4.3156e-02, 4.7687e-01, -1.4526e+00, 2.1802e+00, -2.0264e+00, 1.2188e+00, -4.2288e-01, 5.6969e-02),
    8: (0.0, -3.6106e-01, 1.762e-01, 7.7633e-02, -2.2675e-01, 2.2961e-01, -3.2611e-01, 3.5689e-01, -1.6531e-01, 2.1017e-02),
    9: (0.0, -2.6493e-01, 8.3314e-02, 1.527e-01, -2.3999e-01, 1.6722e-01, -7.0208e-02, 1.7245e-02, -6.398e-03, 3.5426e-03),
    10: (0.0, -7.8751e-02, -1.1628e-01, 4.7821e-02, 8.3786e-02, -1.3077e-01, 7.2749e-02, -2.3729e-02, 5.0949e-03, -7.9882e-04),
    11: (-2.6511, 4.9284e-02, -1.14e-01, 6.6673e-02, -1.676e-02, 9.8095e-03, -6.0952e-03, 1.6588e-03, -2.2206e-04, 1.6618e-05),
    12: (-2.9825, -1.7332e-01, 7.6705e-02, -9.2211e-03, -9.1654e-04, 2.0875e-04, 3.1996e-05, -1.0785e-05, 1.0239e-06, -3.587e-08),
    13: (-16.353, -1.3055e-01, 6.5641e-02, -2.5369e-02, 6.5262e-03, -1.0954e-03, 1.113e-04, -6.4079e-06, 1.8103e-07, 4.9033e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340423B2/embodiment-1")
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

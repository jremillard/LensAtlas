"""US12468119B2/embodiment-1: miniature camera lens, 5 elements, 2.84 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.84 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.078, None),  # 1: stop
    (2.1741, 0.753, (1.545, 56.1)),
    (11.4335, 0.147, None),
    (INF, 0.105, None),
    (3.557, 0.235, (1.686, 18.4)),  # 5
    (3.0786, 0.224, None),
    (-4.3431, 0.547, (1.544, 56)),
    (-19.5914, 0.061, None),
    (INF, 0.079, None),
    (1.3636, 0.397, (1.544, 56)),  # 10
    (1.3524, 0.125, None),
    (0.5537, 0.402, (1.544, 56)),
    (0.5683, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.32, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (2.10314, -5.331389998e-02, 2.346645223e-02, -1.992956645e-01, 2.032726673e-01, 1.701899074e-01, -3.858757033e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (94.2794, -1.50242986e-01, -3.840098337e-02, 1.76192894e-01, -1.305910491e+00, 3.435116812e+00, -4.252801807e+00, 2.136606825e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (10.4963, -2.549187348e-01, -4.049856934e-01, 7.076238094e-01, -1.694023461e+00, 1.786027886e+00, -4.960296954e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-7.57342, -2.473218277e-02, -6.057907323e-01, 2.015075656e+00, -5.168065717e+00, 8.854247929e+00, -9.298081434e+00, 5.313648911e+00, -1.243078135e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.465812, 5.893928457e-02, -2.454753855e-01, -2.097082873e-01, 4.865932603e+00, -1.699859444e+01, 3.168321512e+01, -3.561413803e+01, 2.393420312e+01, -8.79568947e+00, 1.353506324e+00, 0.0, 0.0, 0.0, 0.0),
    8: (97.0922, -2.886372219e-01, -7.572171693e-01, 3.545250929e+00, -1.030648763e+01, 2.200580385e+01, -3.228696377e+01, 3.106246595e+01, -1.854747715e+01, 6.20124951e+00, -8.837274138e-01, 0.0, 0.0, 0.0, 0.0),
    10: (-5.02382, -4.187805509e-02, 6.173089769e-01, -1.674528357e+00, 5.461001525e-01, 5.92396026e+00, -1.550009728e+01, 2.060113401e+01, -1.747634974e+01, 1.007103489e+01, -3.970311597e+00, 1.032178845e+00, -1.59750046e-01, 1.112669163e-02, 0.0),
    11: (-39.4955, -1.406185476e+00, 7.793056598e+00, -2.305726714e+01, 4.40062605e+01, -5.729829223e+01, 5.230629198e+01, -3.401135596e+01, 1.582145732e+01, -5.22058969e+00, 1.191656955e+00, -1.787038146e-01, 1.582121682e-02, -6.259939044e-04, 0.0),
    12: (-3.94108, -1.515912171e+00, 3.944645299e+00, -8.920913044e+00, 1.510962885e+01, -1.777632339e+01, 1.459080166e+01, -8.514585708e+00, 3.581601477e+00, -1.090213388e+00, 2.381412269e-01, -3.641419168e-02, 3.702197454e-03, -2.248642061e-04, 6.174533489e-06),
    13: (-2.38089, -8.550673596e-01, 1.634769918e+00, -2.379052208e+00, 2.67633152e+00, -2.268699606e+00, 1.425573607e+00, -6.601131194e-01, 2.24653788e-01, -5.587280768e-02, 1.001588692e-02, -1.258566792e-03, 1.051125221e-04, -5.237619221e-06, 1.177773476e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468119B2/embodiment-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

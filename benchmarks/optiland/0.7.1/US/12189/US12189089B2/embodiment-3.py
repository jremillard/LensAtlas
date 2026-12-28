"""US12189089B2/embodiment-3: wide-angle lens, 7 elements, 2.88 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 2.2
HALF_FIELD = 57.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.663, 0.453, (1.544, 56.11)),  # 1
    (9.371, 0.911, None),
    (INF, -0.013, None),  # 3: stop
    (6.968, 0.427, (1.535, 55.79)),
    (-9.77, 0.033, None),  # 5
    (-18.037, 0.707, (1.535, 55.79)),
    (-1.805, 0.06, None),
    (3.487, 0.34, (1.661, 20.38)),
    (2.092, 0.574, None),
    (-5.238, 1.011, (1.544, 56.11)),  # 10
    (-1.255, 0.06, None),
    (43.567, 0.395, (1.661, 20.38)),
    (-6.99, 0.142, None),
    (-24.376, 0.454, (1.644, 22.75)),
    (1.447, 0.583, None),  # 15
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.512, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-16.42, 1.492e-01, -9.846e-02, 8.568e-02, -6.497e-02, 3.811e-02, -1.556e-02, 4.076e-03, -6.145e-04, 4.019e-05),
    2: (33.91, 1.963e-01, 3.038e-02, -4.703e-01, 1.527e+00, -2.763e+00, 3.153e+00, -2.211e+00, 8.731e-01, -1.494e-01),
    4: (-20.63, -4.239e-02, 7.903e-01, -9.647e+00, 6.347e+01, -2.535e+02, 6.242e+02, -9.273e+02, 7.626e+02, -2.668e+02),
    5: (89.34, 4.431e-02, 4.072e-02, -2.225e+00, 1.11e+01, -3.027e+01, 5.009e+01, -5.061e+01, 2.915e+01, -7.4e+00),
    6: (99.0, 5.755e-02, -5.79e-02, -1.078e+00, 4.885e+00, -1.078e+01, 1.365e+01, -1.004e+01, 4.12e+00, -7.708e-01),
    7: (-2.211, -1.191e-01, 2.539e-01, -7.368e-01, 1.694e+00, -2.844e+00, 3.24e+00, -2.358e+00, 9.754e-01, -1.724e-01),
    8: (-4.988, -1.622e-01, 2.368e-01, -5.073e-01, 9.128e-01, -1.167e+00, 9.985e-01, -5.455e-01, 1.712e-01, -2.344e-02),
    9: (-6.251, -2.852e-02, -3.305e-02, 1.006e-01, -1.273e-01, 9.476e-02, -4.298e-02, 1.077e-02, -1.08e-03, -2.254e-05),
    10: (6.572, 4.05e-02, 3.137e-02, -1.08e-01, 1.688e-01, -1.55e-01, 8.755e-02, -3.001e-02, 5.746e-03, -4.721e-04),
    11: (-3.937, -1.935e-02, -1.764e-02, 3.659e-02, -4.383e-02, 3.375e-02, -1.527e-02, 3.923e-03, -5.209e-04, 2.713e-05),
    12: (99.0, -1.985e-02, 3.707e-02, -3.986e-02, 2.259e-02, -1.276e-02, 5.771e-03, -1.61e-03, 2.409e-04, -1.472e-05),
    13: (-11.04, -4.112e-02, 1.11e-01, -9.796e-02, 4.497e-02, -1.251e-02, 2.221e-03, -2.486e-04, 1.611e-05, -4.613e-07),
    14: (27.07, 7.503e-03, -5.298e-02, 3.057e-02, -6.792e-03, 2.504e-04, 1.835e-04, -3.949e-05, 3.398e-06, -1.12e-07),
    15: (-1.934, -1.171e-01, 3.57e-02, -3.951e-03, -1.205e-03, 5.595e-04, -1.009e-04, 9.741e-06, -4.945e-07, 1.037e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12189089B2/embodiment-3")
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

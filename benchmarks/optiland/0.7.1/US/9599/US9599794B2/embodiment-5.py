"""US9599794B2/embodiment-5: wide-angle lens, 5 elements, 3.065 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.065 / 2
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.66747, 0.431952, (1.632, 23.4)),  # 1
    (84.562, 0.069027, None),
    (INF, -0.01908, None),  # 3: stop
    (2.69269, 0.2, (1.607, 23.4)),
    (1.55934, 0.100242, None),  # 5
    (4.70055, 2.25, (1.565, 58)),
    (-0.9237, 0.05, None),
    (-1.04152, 0.598757, (1.65, 21.4)),
    (-1.29923, 0.585336, None),
    (-3.36408, 0.348098, (1.607, 23.4)),  # 10
    (2.49287, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.187776, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-20.409862, 8.72174e-02, 1.86456e-01, -6.39583e-01, 1.16587e+00, -1.0128e+00, 3.60468e-01),
    2: (-50.0, 1.82767e-01, -3.08069e-01, 1.58756e+00, -4.3991e+00, 6.21485e+00, -3.31305e+00),
    4: (-25.275868, -6.50662e-02, 2.56544e-01, -9.80983e-01, 1.51705e+00, -1.09419e+00, 2.97785e-01),
    5: (-10.360545, 1.40014e-03, -5.81609e-02, 1.80683e-01, -5.94848e-01, 7.61806e-01, -3.55213e-01),
    6: (15.506475, -3.72628e-02, 3.26572e-02, 1.28574e-01, -4.63607e-01, 4.88346e-01, -1.8536e-01),
    7: (-1.645885, 6.80061e-02, -5.70807e-02, 8.54659e-03, 1.64631e-03, -1.35234e-03, 2.38182e-04),
    8: (-1.405897, -1.32198e-02, 5.7014e-03, -2.17676e-03, 1.30469e-03, 6.51734e-04, -3.69938e-04),
    9: (-0.666247, -4.25923e-03, 1.40484e-02, 2.25448e-03, 3.95482e-06, -4.82939e-05, -1.45207e-06),
    10: (0.996858, 1.02826e-02, -1.41432e-02, 3.68819e-03, -5.04344e-04, 1.09487e-04, -2.43801e-05),
    11: (-5.109491, -2.56356e-02, 2.23066e-03, -1.30581e-04, -6.10154e-07, -1.25194e-07, -2.78538e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9599794B2/embodiment-5")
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

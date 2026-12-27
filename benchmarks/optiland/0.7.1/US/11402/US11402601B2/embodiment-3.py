"""US11402601B2/embodiment-3: miniature camera lens, 7 elements, 3.9 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.9 / 1.85
HALF_FIELD = 44.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.87, 0.395, (1.545, 56.1)),  # 1
    (2.917, 0.157, None),
    (INF, 0.364, None),  # 3: stop
    (8.31, 0.501, (1.544, 56)),
    (-4.111, 0.036, None),  # 5
    (-11.953, 0.23, (1.669, 19.5)),
    (9.527, 0.176, None),
    (-14.001, 0.259, (1.614, 26)),
    (17.107, 0.148, None),
    (-4.745, 0.715, (1.566, 37.4)),  # 10
    (-1.034, 0.05, None),
    (-33.778, 0.35, (1.669, 19.5)),
    (4.453, 0.323, None),
    (1.548, 0.38, (1.614, 26)),
    (0.888, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.695, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.63418, -7.6189e-03, 1.0132e-01, -1.803e-01, 1.4707e-01, -5.489e-02, 0.0, 0.0, 0.0, 0.0),
    2: (-3.4237, 2.5469e-02, -9.7951e-03, -3.1281e-02, -7.5113e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-50.668, -8.6188e-03, -1.3633e-01, 1.1528e-01, -1.4368e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-31.188, 7.223e-03, -8.7498e-01, 1.9295e+00, -1.8815e+00, 6.417e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-23.409, 9.2689e-02, -1.2826e+00, 2.6985e+00, -2.3399e+00, 7.0633e-01, 0.0, 0.0, 0.0, 0.0),
    7: (-99.0, 5.7203e-02, -3.7118e-01, 2.7501e-01, 1.298e-02, -1.4344e-01, 5.3868e-02, 0.0, 0.0, 0.0),
    8: (76.259, -8.3072e-02, 3.9448e-01, -7.3201e-01, -3.4414e-01, 8.9906e-01, -3.1315e-01, 0.0, 0.0, 0.0),
    9: (99.0, -3.4448e-01, 1.0686e+00, -1.67e+00, 1.1691e+00, -3.6931e-01, 4.2129e-02, 0.0, 0.0, 0.0),
    10: (1.8113, -4.2034e-01, 1.167e+00, -1.6283e+00, 1.3193e+00, -6.1799e-01, 1.5286e-01, -1.5276e-02, 0.0, 0.0),
    11: (-1.5471, 1.5306e-01, -1.6892e-01, 1.3803e-01, -2.9879e-01, 3.9985e-01, -2.5576e-01, 8.2627e-02, -1.2945e-02, 7.7865e-04),
    12: (-81.988, 3.7926e-01, -3.4175e-01, 1.1931e-01, -2.7492e-02, 2.4759e-02, -2.0659e-02, 7.9848e-03, -1.4435e-03, 1.0015e-04),
    13: (-58.189, 2.247e-01, -8.8248e-02, -1.6631e-01, 2.0415e-01, -1.1091e-01, 3.4317e-02, -6.1572e-03, 5.9485e-04, -2.3936e-05),
    14: (-2.2259, -2.4979e-01, 4.2645e-02, 3.5805e-02, -2.8988e-02, 1.0798e-02, -2.3387e-03, 2.9595e-04, -2.0213e-05, 5.7473e-07),
    15: (-3.8165, -1.399e-01, 1.3821e-02, 2.5087e-02, -1.2661e-02, 2.8643e-03, -3.6337e-04, 2.6497e-05, -1.029e-06, 1.624e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11402601B2/embodiment-3")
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

"""US11249282B2/embodiment-1: miniature camera lens, 7 elements, 3.7 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.7 / 1.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.49, None),  # 1: stop
    (1.712, 0.669, (1.545, 56)),
    (4.077, 0.03, None),
    (2.755, 0.2, (1.68, 18.4)),
    (2.763, 0.22, None),  # 5
    (INF, 0.176, None),
    (-109.732, 0.608, (1.544, 55.9)),
    (-3.195, 0.049, None),
    (-3.074, 0.231, (1.66, 20.4)),
    (-37.85, 0.139, None),  # 10
    (4.605, 0.301, (1.68, 18.4)),
    (2.279, 0.126, None),
    (2.143, 0.489, (1.614, 26)),
    (-2.307, 0.412, None),
    (-2.717, 0.3, (1.607, 26.6)),  # 15
    (2.299, 0.373, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.6299, 1.8822e-02, 4.1909e-03, 2.1178e-02, -3.5729e-02, 3.0294e-02, -9.4663e-03, 0.0, 0.0),
    3: (-40.364, -1.7902e-01, 3.8148e-01, -4.0315e-01, 2.214e-01, -5.4307e-02, 2.4995e-03, 0.0, 0.0),
    4: (-0.85488, -2.7056e-01, 3.6004e-01, -2.3533e-01, -1.405e-02, 1.0337e-01, -3.4422e-02, 0.0, 0.0),
    5: (-1.0217, -7.4862e-02, 7.2106e-02, -9.4133e-02, 1.9297e-01, -2.1487e-01, 1.0149e-01, 0.0, 0.0),
    7: (-90.0, -4.9311e-02, -7.1788e-02, 8.6681e-02, -1.3387e-01, 5.6986e-02, 6.5324e-03, 0.0, 0.0),
    8: (-0.6251, 1.3097e-01, -7.8142e-01, 1.356e+00, -1.3472e+00, 7.026e-01, -1.4708e-01, 0.0, 0.0),
    9: (1.8228, 2.6434e-01, -1.1298e+00, 1.9572e+00, -1.8249e+00, 8.7147e-01, -1.6502e-01, 0.0, 0.0),
    10: (90.0, 8.5113e-02, -3.4034e-01, 3.7417e-01, -1.9014e-01, 1.8696e-02, 9.1085e-03, 0.0, 0.0),
    11: (4.9515, -3.656e-01, 8.925e-01, -1.5162e+00, 1.4714e+00, -8.167e-01, 2.393e-01, -2.8999e-02, 0.0),
    12: (-18.863, -4.8459e-01, 8.3974e-01, -1.0367e+00, 7.4761e-01, -2.9655e-01, 6.0489e-02, -4.9734e-03, 0.0),
    13: (-0.094155, -2.2966e-01, 2.3691e-01, -1.7802e-01, -7.7411e-03, 6.3326e-02, -2.8916e-02, 5.3859e-03, -3.7464e-04),
    14: (-35.091, 1.8012e-02, 1.872e-01, -2.8354e-01, 1.7298e-01, -5.6318e-02, 1.0321e-02, -1.0048e-03, 4.0318e-05),
    15: (-0.1758, -1.4973e-02, -1.0941e-01, 1.1889e-01, -5.1692e-02, 1.2179e-02, -1.6342e-03, 1.1763e-04, -3.5291e-06),
    16: (-9.6371, -1.2228e-01, 6.1046e-02, -2.6015e-02, 8.3997e-03, -1.9499e-03, 3.0391e-04, -2.9006e-05, 1.2855e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11249282B2/embodiment-1")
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

"""US8743483B2/embodiment-4: miniature camera lens, 6 elements, 3.38 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.38 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.739, 0.243, (1.53, 55.8)),  # 1
    (1.364, 0.167, None),
    (INF, -0.113, None),  # 3: stop
    (1.364, 0.447, (1.542, 62.9)),
    (22.925, 0.62, None),  # 5
    (-2.071, 0.33, (1.64, 23.3)),
    (-7.02, 0.121, None),
    (2.851, 0.496, (1.544, 55.9)),
    (9.73, 0.212, None),
    (-27.789, 0.406, (1.544, 55.9)),  # 10
    (-1.42, 0.193, None),
    (3.278, 0.413, (1.544, 55.9)),
    (0.822, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.212, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.9361, -4.3241e-02, -2.353e-02, 2.3902e-02, -9.7529e-02, 9.5146e-02, -2.7874e-02, 0.0),
    2: (-1.0116, -1.7893e-01, -1.763e-02, 9.1137e-02, -2.3692e-01, 2.7131e-01, -1.0677e-01, 0.0),
    4: (-1.7916, -2.6502e-02, -9.9954e-04, 1.6302e-02, 3.0709e-02, -1.3152e-01, 0.0, 0.0),
    5: (-1.0, -2.8198e-02, -8.949e-03, -7.975e-02, 1.0903e-01, -1.9632e-01, 0.0, 0.0),
    6: (2.8784, -8.9347e-02, -3.0132e-02, -1.5805e-01, 6.3563e-01, -5.6597e-01, 1.2807e-01, 0.0),
    7: (6.497, -1.1055e-01, -1.5533e-01, 2.4902e-01, -7.2215e-02, 1.3599e-02, -4.9999e-03, 0.0),
    8: (-0.45808, -3.4694e-02, -1.6381e-01, 1.2506e-01, -1.6408e-02, -1.6804e-02, 5.3584e-03, 0.0),
    9: (-20.0, 1.4528e-01, -3.5046e-01, 1.8604e-01, 4.5359e-03, -4.0498e-02, 1.4382e-02, -1.5684e-03),
    10: (9.706, 3.5369e-01, -3.4228e-01, 1.3114e-01, -1.4384e-02, -7.4001e-03, 2.8296e-03, -2.8649e-04),
    11: (-2.6336, 4.4905e-01, -2.7727e-01, 7.8462e-02, -8.1178e-03, -1.0549e-03, 3.1026e-04, -1.811e-05),
    12: (-7.8542, -1.9006e-01, 5.5811e-02, 1.8825e-02, -1.4737e-02, 3.4398e-03, -3.5188e-04, 1.3193e-05),
    13: (-4.1431, -1.4718e-01, 9.2791e-02, -4.0601e-02, 1.1e-02, -1.8353e-03, 1.7439e-04, -7.1406e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743483B2/embodiment-4")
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

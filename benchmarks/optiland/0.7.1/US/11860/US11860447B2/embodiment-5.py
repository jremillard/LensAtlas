"""US11860447B2/embodiment-5: camera lens, 5 elements, 10.41 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.41 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.294, None),  # 1: stop
    (3.016, 1.877, (1.545, 56.1)),
    (-12.045, 0.064, None),
    (14.627, 0.547, (1.669, 19.5)),
    (4.234, 2.839, None),  # 5
    (-11.801, 0.3, (1.544, 56)),
    (4.174, 0.057, None),
    (INF, 0.41, None),
    (11.944, 0.38, (1.686, 18.4)),
    (25.901, 0.793, None),  # 10
    (-5.74, 0.842, (1.705, 17)),
    (-9.2, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.163, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.39857, 4.4621e-04, 6.2624e-05, 9.7213e-05, -7.5316e-05, 2.1853e-05, -2.9459e-06, 1.4026e-07, 0.0, 0.0),
    3: (17.708, -3.7706e-03, 5.3378e-03, -1.6245e-03, 2.6328e-04, -2.3248e-05, 9.4899e-07, 0.0, 0.0, 0.0),
    4: (-42.155, -1.5531e-02, 5.5312e-03, -2.5901e-04, -2.7765e-04, 6.7679e-05, -4.5687e-06, 0.0, 0.0, 0.0),
    5: (-19.887, 1.9686e-02, -1.4456e-02, 9.0735e-03, -3.0876e-03, 5.1169e-04, -1.9991e-05, -2.4956e-06, 0.0, 0.0),
    6: (30.366, -4.5947e-02, -5.4404e-02, 8.51e-02, -5.2072e-02, 1.3151e-02, -6.2697e-04, -1.4547e-04, 0.0, 0.0),
    7: (-36.425, 1.3158e-02, -7.4095e-02, 5.3701e-02, -1.2002e-02, -3.7493e-03, 1.4312e-03, 0.0, 0.0, 0.0),
    9: (20.199, -1.1529e-01, 2.4515e-01, -4.4186e-01, 3.9098e-01, -1.9969e-01, 5.8242e-02, -8.6936e-03, 4.966e-04, 0.0),
    10: (-59.0, -1.3109e-01, 2.9431e-01, -4.4135e-01, 3.6149e-01, -1.7686e-01, 5.1583e-02, -8.1554e-03, 5.3076e-04, 0.0),
    11: (-9.6681, -1.6093e-01, 2.3813e-01, -2.1907e-01, 1.2531e-01, -4.6899e-02, 1.1643e-02, -1.8789e-03, 1.8238e-04, -8.2084e-06),
    12: (0.99798, -2.3604e-01, 2.8848e-01, -2.4694e-01, 1.4335e-01, -5.633e-02, 1.4603e-02, -2.3752e-03, 2.1833e-04, -8.6099e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11860447B2/embodiment-5")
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

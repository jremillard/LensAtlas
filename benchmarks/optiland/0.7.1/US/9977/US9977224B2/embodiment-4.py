"""US9977224B2/embodiment-4: miniature camera lens, 6 elements, 5.68 mm, f/1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.68 / 1.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.351, 1.8, (1.535, 55.8)),  # 1
    (35.282, 0.14, None),
    (INF, 0.03, None),  # 3: stop
    (46.729, 0.201, (1.671, 19.5)),
    (4.288, 0.038, None),  # 5
    (2.3, 0.596, (1.535, 55.8)),
    (3.87, 0.913, None),
    (-56.464, 0.435, (1.639, 23.3)),
    (-4.286, 0.059, None),
    (-2.493, 0.382, (1.583, 30.2)),  # 10
    (56.685, 0.068, None),
    (8.312, 1.2, (1.671, 19.5)),
    (6.302, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.319, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.5666, 1.1781e-02, -7.044e-04, 6.198e-04, -2.0817e-04, 1.6088e-05, 0.0, 0.0),
    2: (-90.0, 5.7135e-02, -5.4412e-02, 2.0254e-02, -3.5311e-03, 2.4013e-04, 0.0, 0.0),
    4: (49.328, 2.2805e-01, -2.1981e-01, 9.6342e-02, -1.8724e-02, 1.3247e-03, 0.0, 0.0),
    5: (-38.84, 3.2012e-01, -2.3656e-01, 2.3409e-02, 3.9435e-02, -1.0196e-02, 0.0, 0.0),
    6: (-15.353, 1.8326e-01, -6.3462e-02, -8.3611e-02, 7.3259e-02, -1.5091e-02, 0.0, 0.0),
    7: (-24.132, 1.8248e-02, 2.0668e-02, -4.4918e-02, 2.746e-02, -6.3058e-03, 0.0, 0.0),
    8: (-90.0, -9.8262e-02, 8.0799e-02, -1.7495e-01, 1.5258e-01, -8.3638e-02, 1.9593e-02, 0.0),
    9: (-42.868, -2.821e-01, 3.112e-01, -3.3162e-01, 2.5187e-01, -1.1358e-01, 2.1274e-02, 0.0),
    10: (-2.5547, -1.621e-01, 2.2536e-01, -2.2682e-01, 1.7312e-01, -7.7817e-02, 1.3705e-02, 0.0),
    11: (90.0, -2.2748e-02, 3.7134e-03, 4.3273e-03, -6.3985e-03, 2.1526e-03, -2.3597e-04, 0.0),
    12: (-90.0, -4.5448e-02, -2.0795e-02, 4.9507e-02, -3.4248e-02, 1.1691e-02, -1.9831e-03, 1.3288e-04),
    13: (5.0209, -3.5277e-02, -1.0048e-03, 3.3662e-03, -1.3496e-03, 2.4948e-04, -2.1771e-05, 6.3308e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977224B2/embodiment-4")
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

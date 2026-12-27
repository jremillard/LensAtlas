"""US9341820B2/embodiment-7: camera lens, 5 elements, 10.29 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.29 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.848, 2.308, (1.544, 55.9)),  # 1
    (-108.886, 0.323, None),
    (INF, 0.766, None),  # 3: stop
    (-3.968, 0.7, (1.639, 23.5)),
    (37.421, 0.407, None),  # 5
    (-39.068, 1.248, (1.639, 23.5)),
    (-3.501, 0.05, None),
    (4.258, 1.328, (1.639, 23.5)),
    (1.597, 0.239, None),
    (2.211, 2.069, (1.544, 55.9)),  # 10
    (9.024, 0.6, None),
    (INF, 5.5, (1.517, 64.2)),
    (INF, 0.651, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.10328, 3.3169e-05, 4.0545e-05, -1.066e-05, 7.7811e-07, -3.3921e-08, 0.0, 0.0),
    2: (20.0, 2.7671e-03, 3.1316e-05, -3.7921e-05, 2.2008e-06, -4.2425e-08, 0.0, 0.0),
    4: (-6.4516, 7.1187e-03, -5.0689e-04, -1.0253e-04, 1.791e-05, -1.0214e-06, 2.0897e-08, 0.0),
    5: (18.282, -6.9851e-03, 2.9269e-03, -6.2642e-04, 6.7565e-05, -3.5915e-06, 7.55e-08, 0.0),
    6: (16.962, -2.2437e-02, 6.2069e-03, -8.8897e-04, 7.7464e-05, -3.7908e-06, 7.8457e-08, 0.0),
    7: (-8.8989, -4.1634e-03, 1.0557e-03, -1.494e-04, 1.839e-05, -1.5597e-06, 6.8817e-08, -1.1667e-09),
    8: (-0.7936, 4.5553e-03, -8.1211e-04, -3.0907e-05, 1.1467e-05, -1.0112e-06, 3.0767e-08, 0.0),
    9: (-3.1213, 3.0423e-03, 4.5634e-03, -1.6516e-03, 2.3059e-04, -1.2566e-05, -1.7831e-07, 3.1277e-08),
    10: (-3.8534, 6.0916e-03, 9.7002e-04, -1.19e-04, -1.0488e-04, 2.9858e-05, -3.0469e-06, 1.1106e-07),
    11: (-90.0, 1.3752e-02, -5.6205e-03, 1.7705e-03, -3.9486e-04, 5.5781e-05, -4.3451e-06, 1.4108e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341820B2/embodiment-7")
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

"""US9588318B2/embodiment-8: miniature camera lens, 6 elements, 5.17 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.17 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.123, 0.703, (1.544, 55.9)),  # 1
    (-104.783, 0.053, None),
    (INF, 0.047, None),  # 3: stop
    (5.728, 0.2, (1.65, 21.5)),
    (2.474, 0.39, None),  # 5
    (68.452, 0.437, (1.565, 40)),
    (-7.226, 0.726, None),
    (47.872, 0.718, (1.565, 40)),
    (8.464, 0.191, None),
    (8.789, 0.463, (1.565, 40)),  # 10
    (7.464, 0.189, None),
    (2.636, 0.907, (1.535, 55.7)),
    (1.789, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.279, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0462, 1.2825e-02, 1.7526e-03, -6.3396e-03, 1.4378e-02, -1.6601e-02, 9.5625e-03, -2.306e-03),
    2: (-1.0, -6.5407e-02, 1.6138e-01, -2.085e-01, 1.5729e-01, -6.402e-02, 9.6046e-03, 1.5589e-04),
    4: (-70.003, -1.477e-01, 3.4686e-01, -4.6499e-01, 3.9025e-01, -1.8633e-01, 3.7147e-02, -3.0595e-12),
    5: (-24.025, 3.4865e-02, 2.6148e-02, -4.2102e-02, 4.5329e-02, -3.1768e-02, 9.6605e-03, -1.2083e-10),
    6: (-90.0, -4.2714e-02, 4.0648e-02, -9.8897e-02, 1.3439e-01, -1.1929e-01, 5.4149e-02, -9.3445e-03),
    7: (5.0, -3.4274e-02, -1.8027e-02, 4.1491e-02, -7.9435e-02, 6.9874e-02, -3.3115e-02, 6.4882e-03),
    8: (1.0, -4.1108e-02, -2.5713e-03, 1.276e-02, -2.2126e-02, 1.1494e-02, -2.5791e-03, 2.222e-06),
    9: (-2.0407, -1.2277e-02, -2.9421e-02, 1.7285e-02, -6.2456e-03, 1.1389e-03, -7.572e-05, 9.4077e-08),
    10: (-1.0, 8.581e-02, -9.7907e-02, 4.3341e-02, -1.4166e-02, 2.5707e-03, -1.3898e-04, -8.9715e-06),
    11: (-90.0, 3.473e-02, -2.0928e-02, -1.6424e-03, 2.5273e-03, -5.5614e-04, 5.1482e-05, -1.8111e-06),
    12: (-2.3823, -1.6296e-01, 5.0167e-02, -7.9995e-03, 8.11e-04, -5.7985e-05, 2.8668e-06, -7.2134e-08),
    13: (-5.027, -5.7676e-02, 1.2771e-02, -1.616e-03, 8.6799e-05, -6.9483e-07, 1.1223e-08, -5.2112e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-8")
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

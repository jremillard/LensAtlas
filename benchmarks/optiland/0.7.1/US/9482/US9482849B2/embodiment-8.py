"""US9482849B2/embodiment-8: miniature camera lens, 5 elements, 2.37 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.37 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.103, None),  # 1: stop
    (1.423, 0.33, (1.565, 56)),
    (2.559, 0.168, None),
    (5.652, 0.278, (1.565, 56)),
    (10.523, 0.05, None),  # 5
    (1.936, 0.279, (1.614, 25.6)),
    (2.599, 0.307, None),
    (-1.487, 0.592, (1.565, 56)),
    (-0.616, 0.03, None),
    (-163.399, 0.748, (1.65, 21.4)),  # 10
    (0.903, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.188, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.9011, -3.6637e-02, 2.1301e+00, -1.7093e+01, 6.3176e+01, -1.1853e+02, 8.5534e+01, 0.0),
    3: (-2.9269, -2.0013e-01, 2.9652e-01, -5.6354e+00, 1.7234e+01, -3.2498e+01, 2.8334e+01, 0.0),
    4: (-19.87, -1.3726e-01, -1.1549e+00, 2.991e+00, -1.8676e+01, 4.8561e+01, -3.4926e+01, 0.0),
    5: (-15.305, -8.8078e-01, -2.1787e+00, 2.7158e+01, -1.393e+02, 3.8856e+02, -5.3039e+02, 2.7821e+02),
    6: (-15.93, -8.7061e-01, 6.5169e-01, -3.4503e+00, 1.4411e+01, -1.5646e+01, 8.3941e-01, -9.7457e-02),
    7: (-3.4028, -1.59705e-01, -4.2234e-01, 1.8005e+00, -3.4284e+00, 4.6604e+00, -3.8601e+00, 1.224e+00),
    8: (-0.68262, -2.9907e-02, -5.0342e-01, 2.5776e+00, -3.2288e+00, 1.4334e+00, 3.3824e-01, -4.5562e-01),
    9: (-1.5409, 2.628e-01, -1.3271e+00, 2.9658e+00, -4.197e+00, 4.3562e+00, -2.5739e+00, 6.0211e-01),
    10: (-30.0, -7.4508e-02, 8.7891e-02, -8.392e-02, 3.769e-02, -8.5672e-03, 2.1586e-03, -9.3032e-04),
    11: (-8.8324, -7.6782e-02, 4.3868e-02, -1.9699e-02, 4.3836e-03, -2.5394e-04, -7.3896e-05, 1.0254e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482849B2/embodiment-8")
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

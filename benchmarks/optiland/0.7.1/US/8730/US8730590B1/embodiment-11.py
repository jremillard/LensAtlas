"""US8730590B1/embodiment-11: miniature camera lens, 4 elements, 1.48 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.48 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (1.379, 0.426, (1.616, 49.34)),  # 1
    (1.275, 0.264, None),
    (INF, 0.081, None),  # 3: stop
    (3.274, 0.571, 1.507),
    (-1.631, 0.155, None),  # 5
    (-0.6, 0.48, (1.528, 5.64)),
    (-0.637, 0.03, None),
    (0.736, 0.48, (1.616, 6.82)),
    (0.67, 0.45, None),
    (INF, 0.2, 1.51),  # 10
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.8175, 2.944e-01, 5.2624e-02, 1.5661e-01, -8.2634e-02, 3.1994e-01, 0.0, 0.0),
    2: (-7.3405, 9.1778e-01, -1.0683e+00, 5.183e+00, -9.75e+00, 3.6424e+00, 0.0, 0.0),
    4: (-1.0, -2.8267e-01, 1.4903e+00, -1.8145e+01, 8.363e+01, -1.6675e+02, 0.0, 0.0),
    5: (1.9072, 2.7332e-01, -1.8018e+00, 4.8808e+00, -7.4927e+00, 3.2882e+00, 0.0, 0.0),
    6: (-7.2566, -1.4192e+00, 2.5032e+00, -7.9163e+00, 2.3346e+01, -2.0352e+01, 0.0, 0.0),
    7: (-0.42852, -2.1862e-01, 4.0082e-01, 7.511e-01, -3.6589e+00, 6.2653e+00, 0.0, 0.0),
    8: (-5.8834, 2.9998e-01, -2.1346e+00, 5.4151e+00, -7.4614e+00, 5.7949e+00, -2.3904e+00, 3.9915e-01),
    9: (-2.4599, -4.4843e-01, 2.0428e-01, 5.2293e-01, -9.4715e-01, 6.723e-01, -2.3104e-01, 3.1378e-02),
}  # fmt: skip

ELEMENTS = {2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8730590B1/embodiment-11")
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
        if isinstance(glass, tuple):
            glass = AbbeMaterial(*glass, model="buchdahl")
        elif glass:
            glass = IdealMaterial(glass)
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=glass or "air",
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

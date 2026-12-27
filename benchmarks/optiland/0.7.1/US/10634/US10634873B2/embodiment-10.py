"""US10634873B2/embodiment-10: miniature camera lens, 4 elements, 2.36 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.36 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.156, None),  # 1: stop
    (1.35, 0.542, (1.584, 28.2)),
    (3.785, 0.328, None),
    (-16.605, 0.278, (1.656, 21.3)),
    (-5.7, 0.249, None),  # 5
    (-1.013, 0.38, (1.582, 30.2)),
    (-0.738, 0.182, None),
    (1.467, 0.418, (1.688, 18.7)),
    (0.769, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5044, -1.3187e-01, 2.1246e+00, -1.2215e+01, 3.6256e+01, -5.4434e+01, 3.2161e+01, 0.0),
    3: (10.265, 3.4223e-02, -2.0348e+00, 1.0763e+01, -3.4036e+01, 5.0385e+01, -2.5618e+01, -4.8799e+00),
    4: (-90.0, -5.6092e-01, 2.1196e+00, -1.7129e+01, 6.8427e+01, -1.8863e+02, 2.9953e+02, -1.8799e+02),
    5: (-32.215, -1.7913e-01, -9.4201e-01, 6.7388e+00, -2.7628e+01, 5.4795e+01, -4.9509e+01, 1.7088e+01),
    6: (0.095516, 6.6544e-01, -3.3468e+00, 1.2778e+01, -2.971e+01, 4.5635e+01, -3.9054e+01, 1.373e+01),
    7: (-5.5201, -1.2236e+00, 4.0302e+00, -1.1278e+01, 1.9944e+01, -1.8696e+01, 8.552e+00, -1.5038e+00),
    8: (-0.67958, -6.3155e-01, 5.2657e-01, -2.9289e-01, 1.0103e-01, -1.9624e-02, 1.8249e-03, -5.0883e-05),
    9: (-4.3677, -2.9848e-01, 2.8322e-01, -1.8577e-01, 7.8158e-02, -1.9985e-02, 2.7788e-03, -1.5954e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10634873B2/embodiment-10")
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

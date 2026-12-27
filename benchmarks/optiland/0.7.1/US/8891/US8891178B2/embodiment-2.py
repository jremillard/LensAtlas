"""US8891178B2/embodiment-2: miniature camera lens, 4 elements, 5.74 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.74 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (7.5008, 2.369, 1.524),  # 1
    (2.63081, 1.041, None),
    (INF, 0.161, None),  # 3: stop
    (-3.6081, 1.69, 1.524),
    (-5.1759, 0.1, None),  # 5
    (2.55317, 2.5, (1.524, 2.75)),
    (-2.1856, 0.244, None),
    (-1.59324, 1.062, 1.616),
    (-3.9953, 2.0, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 0.5, None),
    (INF, 0.55, 1.51),
    (INF, 2.451, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.05593, 8.69184e-03, -4.42007e-04, 2.57541e-05, -2.64866e-06, 0.0, 0.0),
    2: (-6.42055, 9.32657e-02, -5.64444e-03, 6.79312e-03, -2.951e-04, 0.0, 0.0),
    4: (-0.675502, 4.97678e-02, -1.99467e-02, 1.94802e-02, -2.05296e-02, 1.22684e-02, -2.95526e-03),
    5: (-7.85324, -1.76382e-02, -3.45383e-03, 1.9018e-03, -1.0758e-03, 2.81804e-04, -3.06855e-05),
    6: (-1.33578, -1.73398e-02, 2.71893e-03, -6.60107e-04, 3.91233e-05, 0.0, 0.0),
    7: (-2.68525, -1.82812e-03, 1.46483e-03, -5.47915e-04, 5.14116e-05, 0.0, 0.0),
    8: (-1.97141, 2.77164e-02, -3.7385e-03, 1.1187e-04, 2.67559e-05, -1.44567e-06, 0.0),
    9: (-7.61229, 2.02439e-02, 6.02738e-04, -4.77163e-04, 1.5265e-05, 1.9091e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8891178B2/embodiment-2")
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

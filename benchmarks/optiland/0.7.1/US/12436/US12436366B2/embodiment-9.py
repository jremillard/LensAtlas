"""US12436366B2/embodiment-9: camera lens, 5 elements, 13.89 mm, f/3.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 13.89 / 3.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.6087, 1.595, (1.511, 56.8)),  # 1
    (-2.6449, -0.409, None),
    (INF, 0.556, None),  # 3: stop
    (-1.6287, 0.654, (1.587, 28.3)),
    (14.8407, 0.283, None),  # 5
    (2.3753, 0.732, (1.68, 18.2)),
    (3.6262, 0.619, None),
    (INF, 0.298, None),
    (17.3553, 0.34, (1.614, 25.6)),
    (11.4616, 1.242, None),  # 10
    (-79.2513, 0.35, (1.534, 56)),
    (-51.2821, -0.31, None),
    (INF, 1.81, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.538, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.133992, -1.8945582e-03, -5.9267933e-04, 8.6798224e-04, -5.0986524e-04, 1.3986041e-04, -1.8866886e-05, 9.5602371e-07, 0.0),
    2: (-7.837, -5.7636818e-03, 3.1034662e-02, -2.6568059e-02, 1.1103012e-02, -2.5282495e-03, 2.9928216e-04, -1.4414183e-05, 0.0),
    4: (-2.98075, 9.0579744e-02, -5.0749216e-02, 1.7702522e-02, -4.6477092e-03, 1.164184e-03, -2.5516647e-04, 3.4519329e-05, -1.9426476e-06),
    5: (40.984, 9.0808835e-02, -7.9583343e-02, 3.9576227e-02, -1.1951722e-02, 2.1222439e-03, -2.0326246e-04, 7.9557525e-06, 0.0),
    6: (-0.439365, 1.169336e-02, -2.500258e-02, 1.4893869e-02, -5.7533973e-03, 1.5450208e-03, -2.5494171e-04, 1.7063556e-05, 0.0),
    7: (2.46682, 7.9957216e-03, -1.6821009e-02, 8.4098988e-03, -4.3368141e-03, 1.8446488e-03, -4.9030914e-04, 4.689849e-05, 0.0),
    9: (41.2956, -1.7885059e-02, 8.4708151e-03, -3.0311472e-03, 5.6510379e-03, -5.1830238e-03, 2.3946643e-03, -5.7769553e-04, 5.4580193e-05),
    10: (40.5697, -1.4045676e-02, 8.5359446e-03, 5.623803e-03, -5.2616196e-03, 2.4518668e-03, -5.8178305e-04, 4.3791715e-05, 3.5701939e-07),
    11: (-90.0, -3.8507921e-02, 7.9069082e-03, -2.6809402e-03, 1.0528398e-03, -2.1301136e-04, -8.230342e-06, 1.5075278e-05, -1.9754724e-06),
    12: (-90.0, -3.4689777e-02, 4.3329373e-03, -7.6275366e-05, -8.9032569e-04, 5.4610249e-04, -1.6423912e-04, 2.4893798e-05, -1.3946305e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436366B2/embodiment-9")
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

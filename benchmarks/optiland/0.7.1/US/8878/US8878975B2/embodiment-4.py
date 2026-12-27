"""US8878975B2/embodiment-4: miniature camera lens, 4 elements, 3.51 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.51 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.30856, 0.595, (1.566, 61.1)),  # 1
    (-25.9105, 0.007, None),
    (INF, 0.035, None),  # 3: stop
    (-5.3798, 0.273, (1.65, 21.4)),
    (11.96, 0.432, None),  # 5
    (-2.34214, 1.081, (1.544, 55.9)),
    (-1.09718, 0.397, None),
    (-4.4487, 0.333, (1.544, 55.9)),
    (1.55872, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 10
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.618534, 9.8412e-03, -6.29738e-02, 8.79599e-02, -2.44312e-01, 0.0, 0.0, 0.0),
    2: (1.0, -4.91295e-02, -2.37947e-02, -1.67767e-01, 8.43736e-02, 0.0, 0.0, 0.0),
    4: (-50.0, 1.90546e-01, -5.45965e-03, -1.12587e-01, 2.38133e-01, 5.46028e-02, 0.0, 0.0),
    5: (50.0, 3.29033e-01, -8.63707e-02, 2.866e-01, 0.0, 0.0, 0.0, 0.0),
    6: (3.22863, -1.6078e-02, -2.7788e-02, -7.2134e-02, -2.71415e-01, 4.17283e-01, -1.29146e-01, -3.36372e-01),
    7: (-4.58661, -1.47442e-01, 1.10697e-01, -4.06843e-02, -1.34492e-02, 9.75578e-03, 1.88754e-03, -1.65908e-03),
    8: (1.59537, -7.22113e-02, 3.04849e-02, -1.8333e-03, -5.23816e-04, -1.20641e-04, 4.45191e-05, -1.52191e-06),
    9: (-11.3562, -7.37793e-02, 2.9347e-02, -8.53251e-03, 1.31579e-03, -2.91718e-05, -1.88008e-05, 1.70109e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-4")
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

"""US8878975B2/embodiment-2: miniature camera lens, 4 elements, 3.56 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.56 / 2.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.2789, 0.568, (1.544, 55.9)),  # 1
    (-13.6698, 0.004, None),
    (INF, 0.037, None),  # 3: stop
    (-3.5421, 0.283, (1.65, 21.4)),
    (-181.8182, 0.474, None),  # 5
    (-2.33641, 1.042, (1.544, 55.9)),
    (-1.1115, 0.466, None),
    (-2.54461, 0.32, (1.544, 55.9)),
    (2.00987, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 10
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.626957, 8.03981e-03, -5.17989e-02, 4.90785e-02, -3.00999e-01, 0.0, 0.0, 0.0),
    2: (-50.0, -5.43215e-02, -1.99449e-02, -2.08089e-01, 1.0053e-01, 0.0, 0.0, 0.0),
    4: (-33.7851, 1.77191e-01, -1.17447e-03, 4.35262e-02, -1.89814e-02, 5.46544e-02, 0.0, 0.0),
    5: (-50.0, 3.63911e-01, -7.67522e-02, 2.65532e-01, 0.0, 0.0, 0.0, 0.0),
    6: (2.97722, -2.93012e-02, 1.45347e-02, -5.21446e-02, -2.88862e-01, 4.31401e-01, -5.29572e-02, -3.44417e-01),
    7: (-3.95897, -1.5342e-01, 1.1026e-01, -3.98244e-02, -1.30461e-02, 9.83272e-03, 2.00489e-03, -1.77343e-03),
    8: (-1.73859, -7.22113e-02, 3.04849e-02, -1.8333e-03, -5.23816e-04, -1.20641e-04, 4.45191e-05, -1.52191e-06),
    9: (-14.6948, -7.37793e-02, 2.9347e-02, -8.53251e-03, 1.31579e-03, -2.91718e-05, -1.88008e-05, 1.70109e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-2")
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

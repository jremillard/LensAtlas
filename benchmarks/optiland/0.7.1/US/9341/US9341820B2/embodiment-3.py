"""US9341820B2/embodiment-3: miniature camera lens, 5 elements, 8.55 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.55 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.552, None),  # 1: stop
    (5.069, 3.0, (1.544, 55.9)),
    (-5.246, 0.4, None),
    (-2.152, 0.5, (1.607, 26.6)),
    (4.091, 0.2, None),  # 5
    (4.631, 0.613, (1.65, 21.4)),
    (83.211, 0.156, None),
    (1.971, 1.513, (1.544, 55.9)),
    (118.721, 0.347, None),
    (-4.6, 0.814, (1.544, 55.9)),  # 10
    (31.924, 0.703, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.847, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3585, 1.4218e-04, -1.6306e-04, -1.8191e-05, 2.0653e-06, -4.3682e-07, 8.8272e-09, 0.0),
    3: (-27.767, -7.2498e-04, -2.2655e-03, 3.1377e-04, -2.0134e-06, -2.6454e-06, 1.519e-07, 0.0),
    4: (-4.8579, 1.3121e-02, -7.1197e-03, 2.3747e-03, -5.147e-04, 7.2456e-05, -5.8702e-06, 2.0401e-07),
    5: (-33.016, -2.6116e-02, 5.6094e-03, -4.9389e-04, -2.5719e-05, 1.2238e-06, 7.8554e-07, -5.0865e-08),
    6: (-0.77355, -5.2539e-02, 9.8318e-03, -1.0851e-03, 1.1517e-05, 5.3802e-06, 4.4894e-07, -6.0659e-08),
    7: (-50.0, -2.1894e-02, 7.665e-03, -2.7259e-03, 6.7769e-04, -1.021e-04, 8.7551e-06, -3.1472e-07),
    8: (-4.689, 7.2604e-03, 2.8813e-03, -2.6818e-03, 9.3204e-04, -1.9913e-04, 2.2273e-05, -9.6382e-07),
    9: (-20.0, 5.6113e-03, 4.4644e-03, -2.635e-03, 1.2824e-03, -3.7993e-04, 5.3812e-05, -2.8329e-06),
    10: (-9.118, 9.2445e-03, 5.9422e-03, -3.9193e-03, 1.6956e-03, -4.1985e-04, 5.2563e-05, -2.5861e-06),
    11: (-20.0, 2.0017e-02, -1.3504e-03, -3.5177e-04, 6.5017e-05, 5.1341e-06, -2.1823e-06, 1.417e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341820B2/embodiment-3")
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

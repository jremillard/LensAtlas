"""US12493168B2/embodiment-7: miniature camera lens, 7 elements, 1.85 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.85 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.409, 1.0, (1.804, 46.6)),  # 1
    (6.2715, 4.137, None),
    (35.539, 0.7, (1.729, 54.7)),
    (4.1608, 2.873, None),
    (-109.1432, 1.404, (1.614, 25.6)),  # 5
    (-9.1429, 0.1, None),
    (INF, 8.077, (1.804, 46.6)),
    (INF, 0.599, None),
    (INF, -0.497, None),  # 9: stop
    (2.7662, 0.966, (1.544, 56)),  # 10
    (-36.0995, 0.279, None),
    (4.493, 0.22, (1.669, 19.5)),
    (1.9988, 0.12, None),
    (2.9187, 0.877, (1.544, 56)),
    (-8.8822, 0.519, None),  # 15
    (INF, 1.2, None),
    (-14.5052, 1.006, (1.587, 28.3)),
    (6.5649, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.517, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    5: (0.0, -8.215928e-04, -3.363377e-05, 3.823184e-06, 2.365583e-07, -8.354685e-08, 6.926078e-09, -1.998235e-10, 1.359777e-11, 0.0, 0.0),
    6: (1.6441, 3.910284e-04, -3.39941e-05, 4.855592e-06, 3.953207e-07, -1.593223e-07, 1.700951e-08, -7.972584e-10, 0.0, 0.0, 0.0),
    10: (-0.156064, 3.437411e-03, 1.124424e-03, -8.349833e-04, 5.040991e-04, -1.099144e-04, 1.679475e-06, 2.992153e-06, 0.0, 0.0, 0.0),
    11: (98.9999, 1.87592e-02, -1.208208e-02, 6.307817e-03, -2.225928e-03, 4.966422e-04, -4.96945e-05, 7.091591e-07, 0.0, 0.0, 0.0),
    12: (-11.6462, -3.186297e-02, 1.07581e-02, -1.205607e-02, 1.143127e-02, -5.939267e-03, 1.605405e-03, -1.779283e-04, 0.0, 0.0, 0.0),
    13: (-0.16725, -7.99096e-02, 3.903083e-02, -3.452452e-02, 2.446985e-02, -9.516006e-03, 1.326607e-03, 2.453543e-04, -8.86208e-05, 5.475187e-06, 0.0),
    14: (0.0, -2.006448e-02, 1.301574e-02, -1.418738e-02, 8.685801e-03, -2.008169e-03, -2.954399e-04, 2.122782e-04, -2.538101e-05, 0.0, 0.0),
    15: (0.0, -3.898615e-03, 2.073887e-04, 1.614821e-03, -3.575251e-04, -2.401585e-03, 3.44404e-03, -2.231303e-03, 7.936262e-04, -1.522981e-04, 1.25201e-05),
    17: (0.0, -3.572648e-02, 9.154149e-03, -2.35606e-02, 3.244489e-02, -2.756702e-02, 1.499935e-02, -5.262838e-03, 1.152482e-03, -1.433403e-04, 7.729121e-06),
    18: (0.0, -1.724397e-02, -1.668341e-03, 2.108079e-03, -8.930643e-04, 2.340978e-04, -4.030026e-05, 4.46484e-06, -2.959913e-07, 9.824031e-09, -9.143854e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 10, 5: 12, 6: 14, 7: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12493168B2/embodiment-7")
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

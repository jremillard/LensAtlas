"""US12099168B2/embodiment-6: telephoto lens, 7 elements, 35.719 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 35.719 / 2.4
HALF_FIELD = 6.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.40533454, 8.0, (1.544, 55.96)),  # 1
    (-52.88069175, 0.603, None),
    (-100.4556914, 1.703, (1.635, 23.96)),
    (22.56740171, 1.922, None),
    (INF, 0.09, None),  # 5: stop
    (12.49604602, 2.994, (1.544, 55.96)),
    (15.19273665, 6.639, None),
    (46.7153716, 4.216, (1.544, 55.96)),
    (18.10262284, 0.53, None),
    (30.67150661, 2.301, (1.635, 23.96)),  # 10
    (92.56876311, 4.23, None),
    (856.5146998, 2.705, (1.635, 23.96)),
    (47.60697478, 0.991, None),
    (-15.10370028, 0.975, (1.661, 20.36)),
    (-11.65854527, 0.05, None),  # 15
    (INF, 0.3, (1.517, 64.17)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.0000000000000000003596113, -2.833236e-05, 2.567575e-07, -1.237503e-08, 4.256592e-10, -7.992778e-12, 5.062517e-14, 5.142215e-17, 0.0),
    2: (-0.00000000000000008717325, -9.323965e-05, -3.373958e-05, 3.528009e-06, -1.553874e-07, 3.53814e-09, -4.123685e-11, 1.970749e-13, 0.0),
    3: (-0.00000000000000000000000000005274, 7.041513e-05, -7.789632e-05, 7.778934e-06, -3.57022e-07, 8.661642e-09, -1.085873e-10, 5.593324e-13, 0.0),
    4: (-1.780572, -6.454517e-05, -5.637234e-05, 6.039956e-06, -2.883966e-07, 7.333091e-09, -9.777653e-11, 5.360063e-13, 0.0),
    6: (-7.79826, -8.895464e-05, -7.554237e-06, 1.076438e-06, -3.640551e-08, 3.343183e-10, 0.0, 0.0, 0.0),
    7: (-1.651663, -2.791981e-04, 2.24426e-05, -1.381777e-06, 9.431975e-08, -4.921558e-09, 1.217516e-10, -1.093323e-12, 0.0),
    8: (0.0000000000000000000000000000783, 2.817179e-04, 1.434451e-05, -3.188645e-07, -1.441665e-07, 1.17099e-08, -4.212588e-10, 6.958116e-12, 0.0),
    9: (-0.0000000000000001798642, 9.900692e-04, -1.879508e-04, 2.835451e-05, -2.018936e-06, 5.341913e-08, -4.066323e-10, 7.948187e-12, 0.0),
    10: (0.00000000000000102904, 1.125612e-03, -3.424621e-04, 4.385513e-05, -3.086546e-06, 1.286665e-07, -3.969201e-09, 7.024325e-11, -3.344619e-14),
    11: (-0.000000008272329, 1.177189e-03, -2.56759e-04, 3.015943e-05, -2.372815e-06, 1.407617e-07, -5.83552e-09, 1.183857e-10, -5.081564e-13),
    12: (-0.000000000000004408151, 1.580454e-03, -2.965371e-04, 3.717415e-05, -3.148731e-06, 1.666998e-07, -4.805497e-09, 5.770269e-11, 0.0),
    13: (-90.0, 4.597426e-03, -1.831776e-03, 3.231418e-04, -3.035843e-05, 1.510943e-06, -3.747012e-08, 3.946588e-10, 0.0),
    14: (-3.002219, 1.968174e-02, -9.208128e-03, 1.820264e-03, -1.917145e-04, 1.108013e-05, -3.313342e-07, 4.019262e-09, 0.0),
    15: (-89.99889, 2.131901e-02, -1.000082e-02, 1.943866e-03, -2.02559e-04, 1.176984e-05, -3.602685e-07, 4.535541e-09, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12099168B2/embodiment-6")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

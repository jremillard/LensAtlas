"""US11960061B2/embodiment-3: camera lens, 6 elements, 11.265 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.265 / 2.41
HALF_FIELD = 17.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.097, None),  # 1: stop
    (2.876, 1.857, (1.5444, 55.82)),
    (-6.766, 0.366, None),
    (-4.67, 0.507, (1.661, 20.53)),
    (139.165, 0.851, None),  # 5
    (17.379, 0.243, (1.5444, 55.82)),
    (3.586, 1.089, None),
    (-6.772, 0.23, (1.67, 19.39)),
    (-7.33, 0.307, None),
    (-7.036, 0.646, (1.67, 19.39)),  # 10
    (-4.539, 0.036, None),
    (-8.541, 3.498, (1.5346, 55.69)),
    (-29.67, 0.791, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.334, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.19622, 6.4364e-04, 1.1108e-04, -1.0777e-04, 9.028e-05, -4.7786e-05, 1.4941e-05, -2.8477e-06, 2.9847e-07, -1.3694e-08),
    3: (-52.972, -6.1879e-03, 7.7193e-03, -4.9593e-03, 2.2338e-03, -7.1618e-04, 1.5661e-04, -2.2039e-05, 1.7895e-06, -6.377e-08),
    4: (-33.62, -1.3508e-02, 2.2876e-02, -1.6843e-02, 9.5333e-03, -3.859e-03, 1.0692e-03, -1.9065e-04, 1.961e-05, -8.7922e-07),
    5: (-99.0, 7.2281e-03, 4.8559e-03, 3.157e-03, -5.6118e-03, 5.1384e-03, -2.7614e-03, 9.0068e-04, -1.6328e-04, 1.2716e-05),
    6: (45.679, -6.2386e-02, 5.7394e-02, -2.5889e-02, 8.8617e-03, -3.4547e-03, 1.7097e-03, -6.3933e-04, 1.2859e-04, -1.085e-05),
    7: (2.3405, -5.745e-02, 5.1972e-02, -2.7528e-02, 1.1794e-02, -5.424e-03, 2.334e-03, -6.6493e-04, 9.5258e-05, -6.3985e-06),
    8: (9.5277, 6.9316e-03, -6.1579e-02, 6.1714e-02, -5.126e-02, 3.0221e-02, -1.1219e-02, 2.2405e-03, -1.2438e-04, -1.7558e-05),
    9: (-12.586, 4.0286e-02, -7.5577e-02, 7.2801e-02, -5.3613e-02, 2.8988e-02, -1.0923e-02, 2.6881e-03, -3.8297e-04, 2.369e-05),
    10: (-58.621, 1.5067e-02, -1.7985e-02, 1.9088e-02, -1.0624e-02, 3.4768e-03, -7.0659e-04, 8.8018e-05, -6.1714e-06, 1.8645e-07),
    11: (-8.3733, 7.3588e-03, -2.6604e-02, 2.3312e-02, -1.0759e-02, 3.0459e-03, -5.3704e-04, 5.621e-05, -3.0951e-06, 6.4892e-08),
    12: (-95.288, 1.5803e-04, -1.8116e-02, 1.8675e-02, -9.7001e-03, 2.9983e-03, -5.701e-04, 6.5343e-05, -4.1365e-06, 1.1098e-07),
    13: (-98.733, -3.7073e-03, -2.6176e-04, 3.0467e-05, -1.7028e-05, 4.6118e-06, -6.5935e-07, 5.457e-08, -2.479e-09, 4.779e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11960061B2/embodiment-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

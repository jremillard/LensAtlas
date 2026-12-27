"""US12313820B2/embodiment-1: wide-angle lens, 6 elements, 2.092 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.092 / 2.4
HALF_FIELD = 58.025

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.723, None),  # 1: stop
    (-19.227, 0.28, (1.5352, 56.09)),
    (3.245, 0.944, None),
    (2.456, 0.328, (1.5981, 28.92)),
    (5.264, 0.221, None),  # 5
    (10.34, 0.547, (1.5352, 56.09)),
    (-2.368, 0.273, None),
    (39.245, 0.28, (1.6713, 19.24)),
    (4.303, 0.128, None),
    (-15.696, 1.165, (1.5352, 56.09)),  # 10
    (-0.857, 0.297, None),
    (1.83, 0.353, (1.6287, 23.32)),
    (0.707, 0.534, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.44, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 2.3873e-01, -1.9843e-01, 1.3936e-01, -7.2248e-02, 2.588e-02, -6.1907e-03, 9.4071e-04, -8.2164e-05, 3.1469e-06),
    3: (0.0, 2.8254e-01, -1.5341e-01, -6.7151e-02, 3.0814e-01, -3.7886e-01, 2.3426e-01, -7.9117e-02, 1.4013e-02, -1.0242e-03),
    4: (0.0, -1.018e-01, 6.0694e-02, -1.4758e+00, 6.6146e+00, -1.8438e+01, 3.3584e+01, -3.721e+01, 2.2644e+01, -5.8158e+00),
    5: (0.0, -2.3281e-02, -4.0653e-01, 2.3477e+00, -1.1534e+01, 4.7699e+01, -1.3773e+02, 2.6617e+02, -3.0494e+02, 1.5427e+02),
    6: (0.0, -2.1746e-02, -4.6411e-01, 7.8462e+00, -8.2122e+01, 5.1451e+02, -1.9828e+03, 4.5605e+03, -5.7058e+03, 2.9738e+03),
    7: (0.0, -2.3374e-01, 7.6464e-02, -8.7064e-01, 2.5636e+00, -2.6205e+00, -1.1104e+01, 4.383e+01, -6.2085e+01, 3.2836e+01),
    8: (0.0, -4.5426e-01, 6.507e-01, -3.985e+00, 1.5812e+01, -4.1862e+01, 7.0238e+01, -7.0295e+01, 3.7467e+01, -7.836e+00),
    9: (0.0, -3.1416e-01, 4.0443e-01, -9.0417e-01, 1.9756e+00, -2.9454e+00, 2.7966e+00, -1.6085e+00, 5.1128e-01, -6.9002e-02),
    10: (0.0, -9.8681e-02, 9.6239e-02, -1.8484e-01, 5.8451e-01, -9.7347e-01, 8.5217e-01, -4.1335e-01, 1.0759e-01, -1.1954e-02),
    11: (-1.0, 2.2999e-01, -2.9792e-01, 2.7107e-01, -1.4663e-01, 7.9249e-03, 6.0899e-02, -4.7005e-02, 1.4696e-02, -1.6862e-03),
    12: (-21.075, -4.6261e-02, -3.598e-02, 4.6489e-02, -2.2943e-02, 6.3008e-03, -1.0324e-03, 9.943e-05, -5.0967e-06, 1.0283e-07),
    13: (-4.1343, -7.0897e-02, 2.4382e-02, -4.5854e-03, 2.7232e-04, 5.3448e-05, -1.2687e-05, 1.1326e-06, -4.8038e-08, 7.8349e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12313820B2/embodiment-1")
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

"""US10690893B2/example-3: wide-angle lens, 13 elements, 8.244 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 8.244 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.17896, 4.0, (1.58481, 66.95)),  # 1
    (12.86691, 5.401, None),
    (69.70199, 2.285, (1.56867, 58.27)),
    (11.35606, 4.548, None),
    (-57.75121, 2.307, (1.497, 81.54)),  # 5
    (15.66322, 1.403, None),
    (36.43904, 1.3, (1.92, 19.99)),
    (7.0584, 5.207, (1.68714, 30.92)),
    (-24.97, 0.8, None),
    (-11.58645, 0.95, (1.61493, 62.32)),  # 10
    (-37.87944, 0.386, None),
    (26.21322, 3.5, (1.72539, 28.73)),
    (-18.30061, 2.52, None),
    (INF, 7.671, None),  # 14: stop
    (25.77919, 1.2, (1.89309, 38.69)),  # 15
    (10.55683, 4.61, (1.497, 81.54)),
    (-25.77649, 3.704, None),
    (28.75173, 1.1, (1.78273, 37.08)),
    (13.18996, 6.447, (1.497, 81.54)),
    (-19.33384, 1.0, None),  # 20
    (-24.2111, 1.0, (1.81515, 24.24)),
    (-100.10752, 2.549, None),
    (39.55585, 4.504, (1.69098, 52.95)),
    (-60.34343, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),  # 25
    (INF, 6.856, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    3: (0.0, 1.1711942e-03, 3.2692969e-05, -7.4867099e-05, 1.0840845e-05, 4.6637371e-07, -2.0436275e-07, 1.1771448e-09, 2.1169072e-09, -2.6971186e-11, -1.2596588e-11, 6.8664075e-14, 3.1717031e-14, -3.0886273e-16, 2.4785896e-17, 4.8195569e-18, 1.2319623e-18, -1.3644274e-19),
    4: (0.0, 1.2272858e-03, 1.2917096e-04, -8.9939747e-05, -1.2194867e-05, 8.8047176e-06, -3.3096153e-07, -2.7679652e-07, 1.7019673e-08, 4.8090342e-09, -2.142156e-10, -4.8488866e-11, 9.9181869e-13, 1.1160816e-13, -2.0750252e-14, 4.0740169e-15, 4.8963979e-16, -6.4663177e-17),
    23: (0.0, 1.0542657e-06, -5.924079e-06, -2.4559309e-06, 7.1864435e-07, -4.5140169e-08, -2.9675997e-09, 9.2717041e-11, -2.373257e-10, 7.9773223e-11, -5.0440353e-12, -8.5032836e-13, 1.9796596e-13, -2.1031463e-14, 1.2678276e-15, -3.2536419e-17, 0.0, 0.0),
    24: (0.0, 2.5094717e-05, -8.0239367e-06, -3.1022725e-07, -1.4527491e-08, 1.7533601e-10, 2.5486277e-10, 4.5714608e-11, 4.4578464e-12, 2.7115305e-13, 2.3325936e-14, -3.5555012e-16, -1.2068916e-15, 4.6047448e-17, -6.7151325e-18, 8.2057632e-19, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10690893B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))

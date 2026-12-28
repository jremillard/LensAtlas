"""US20160154221A1/example-1: zoom lens, 17 elements, 16.492 to 53.436 mm, f/2.88 to 2.89. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d12, d23, d28
    1: (16.492, 2.88, 0.8, 19.89, 2, 2.6),
    2: (31.059, 2.74, 12.276, 5.636, 6.395, 7.25),
    3: (53.436, 2.89, 26.783, 0.685, 7.257, 14.396),
}

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    6: (0.0, 0.0, -2.6826923e-05, 4.7863658e-06, -1.8421337e-07, -1.8337031e-08, 1.6991972e-09, 4.0861337e-11, -7.851143e-12, -4.307865e-14, 2.3184894e-14, 4.1106169e-17, -4.8125491e-17, 3.8585298e-19, 2.7390609e-20),
    7: (-2.383308, 0.0, 5.1722084e-05, 1.924965e-05, -4.6557231e-06, 6.808623e-07, -4.6108053e-08, -1.7600435e-09, 4.557412e-10, -5.9515764e-12, -1.949942e-12, 1.9031053e-14, 5.4999737e-15, 1.9283343e-16, -2.0233351e-17),
    13: (0.0, 0.0, 4.1332336e-06, -8.6972277e-06, 1.5350565e-06, -7.8404429e-08, -7.4982002e-09, 8.8156832e-10, -9.4816394e-12, -6.284011e-13, -2.4248166e-14, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0, 1.0143172e-05, -6.3304378e-06, 8.2811414e-07, 1.05711e-08, -6.8812553e-09, -2.0359431e-10, 6.3325383e-11, -3.4680139e-14, -1.5600198e-13, 0.0, 0.0, 0.0, 0.0),
    22: (0.0, 0.0, -4.8240511e-05, 5.2748685e-06, -6.2154451e-07, -4.8032329e-08, 1.3275405e-08, 6.1331416e-10, -2.2421975e-10, -3.4333485e-12, 2.2269472e-12, 2.2654836e-14, -1.4106854e-14, -1.194908e-16, 4.6802864e-17),
    23: (0.0, 0.0, -4.3314253e-07, 1.6554907e-06, 5.7603232e-07, -2.3889843e-07, 2.0442912e-08, 2.1682367e-09, -3.8023797e-10, -5.6322606e-12, 2.8361883e-12, 9.7304729e-15, -1.094833e-14, -5.6980089e-16, 6.3788931e-17),
}  # fmt: skip


def rows(d5, d12, d23, d28):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (86.20982, 2.21, (1.84666, 23.78)),  # 1
        (54.352, 6.0, (1.618, 63.33)),
        (139.31177, 0.1, None),
        (53.19269, 6.34, (1.755, 52.32)),
        (200.56627, d5, None),  # 5
        (141.91654, 1.4, (1.85135, 40.1)),
        (13.47772, 8.57, None),
        (-32.15762, 1.01, (1.6968, 55.53)),
        (17.989, 7.5, (1.90366, 31.31)),
        (-39.71555, 1.38, None),  # 10
        (-21.64392, 1.0, (1.72916, 54.68)),
        (-56.68875, d12, None),
        (27.66531, 4.0, (1.68458, 30.88)),
        (-787.32682, 2.0, None),
        (INF, 3.44, None),  # 15: stop
        (35.85993, 1.01, (1.84666, 23.78)),
        (15.925, 6.28, (1.53775, 74.7)),
        (-48.19335, 0.5, None),
        (396.51587, 3.51, (1.497, 81.54)),
        (-39.578, 0.8, (1.79952, 42.22)),  # 20
        (31.95551, 1.81, None),
        (20.62352, 5.76, (1.61882, 63.58)),
        (-26.89463, d23, None),
        (INF, 0.8, (1.618, 63.33)),
        (22.13057, 2.05, None),  # 25
        (INF, 0.81, (1.84666, 23.78)),
        (45.984, 2.54, (1.497, 81.54)),
        (-121.37904, d28, None),
        (310.67587, 3.0, (1.95906, 17.47)),
        (-80.18906, 19.63, None),  # 30
        (INF, 2.15, (1.54763, 54.98)),
        (INF, 0.7, (1.49784, 54.98)),
        (INF, 0.513, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20160154221A1/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

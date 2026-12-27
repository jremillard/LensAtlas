"""US11106014B2/embodiment-9: miniature camera lens, 9 elements, 6.75 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.75 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.9, None),  # 1: stop
    (2.615, 1.169, (1.545, 56.1)),
    (9.626, 0.077, None),
    (10.718, 0.311, (1.669, 19.5)),
    (5.592, 0.372, None),  # 5
    (INF, 0.154, None),
    (22.045, 0.353, (1.669, 19.5)),
    (14.142, 0.072, None),
    (INF, 0.116, None),
    (23.629, 0.21, (1.549, 50)),  # 10
    (-169.014, 0.075, None),
    (-86.118, 0.487, (1.544, 56)),
    (-25.501, 0.672, None),
    (7.666, 0.468, (1.566, 37.4)),
    (5.028, 0.227, None),  # 15
    (2.632, 0.522, (1.549, 50)),
    (5.358, 1.022, None),
    (-13.723, 0.583, (1.544, 56)),
    (3.978, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 20
    (INF, 0.15, None),
    (441.253, 0.179, (1.517, 64.2)),
    (INF, 0.075, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.65144, 4.7285e-03, 9.7051e-04, -3.9354e-04, 3.3482e-04, -1.3832e-04, 3.1889e-05, -3.4532e-06, 0.0, 0.0),
    3: (-98.35, -1.4109e-02, 1.0885e-02, -2.1998e-03, -5.6756e-04, 2.974e-04, -3.5103e-05, 0.0, 0.0, 0.0),
    4: (24.254, -3.4494e-02, 3.0332e-02, -1.4956e-02, 5.546e-03, -1.6548e-03, 3.4169e-04, -3.0665e-05, 0.0, 0.0),
    5: (8.412, -1.218e-02, 1.6572e-02, -1.0156e-02, 4.6055e-03, -1.4373e-03, 2.2769e-04, 0.0, 0.0, 0.0),
    7: (-45.599, -2.3466e-02, 2.0771e-03, -2.5297e-03, 1.589e-03, -1.1735e-03, 4.4611e-04, -5.3747e-05, 0.0, 0.0),
    8: (29.202, -2.9473e-02, 9.7164e-03, -1.8696e-02, 2.0257e-02, -1.2943e-02, 4.7275e-03, -8.826e-04, 6.5284e-05, 0.0),
    10: (27.535, -3.0471e-02, 3.839e-02, -5.4341e-02, 4.4904e-02, -2.3437e-02, 7.8537e-03, -1.6066e-03, 1.8092e-04, -8.5675e-06),
    11: (88.867, -1.5773e-03, 2.3921e-03, 1.777e-04, -2.4523e-03, 1.8267e-03, -6.0088e-04, 9.8895e-05, -7.5303e-06, 1.8088e-07),
    12: (95.109, 1.3542e-03, -1.0155e-02, 1.5201e-02, -1.1224e-02, 4.7277e-03, -1.1861e-03, 1.7515e-04, -1.4008e-05, 4.6556e-07),
    13: (-73.071, -2.0448e-02, 5.2193e-03, -4.276e-03, 2.1832e-03, -5.8233e-04, 4.9141e-05, 1.0858e-05, -2.5011e-06, 1.3777e-07),
    14: (1.376, -3.1756e-02, 2.697e-02, -2.1423e-02, 1.0698e-02, -3.5528e-03, 7.5615e-04, -9.8416e-05, 7.0757e-06, -2.1325e-07),
    15: (-75.822, -2.3053e-02, 9.4632e-03, -3.611e-03, 1.0033e-03, -2.4227e-04, 4.1262e-05, -4.1284e-06, 2.1508e-07, -4.503e-09),
    16: (-1.4538, -4.8997e-02, 1.841e-02, -1.0221e-02, 3.5291e-03, -7.5307e-04, 9.6909e-05, -7.233e-06, 2.8786e-07, -4.7293e-09),
    17: (-19.355, 2.7373e-02, -1.7784e-02, 4.347e-03, -6.6641e-04, 6.0922e-05, -3.1396e-06, 8.4949e-08, -9.636e-10, 0.0),
    18: (5.0941, -5.0422e-02, 1.2803e-02, -2.4377e-03, 3.4064e-04, -3.0872e-05, 1.7516e-06, -6.023e-08, 1.1504e-09, -9.384e-12),
    19: (-0.55502, -5.6753e-02, 1.391e-02, -2.7763e-03, 3.6982e-04, -3.1216e-05, 1.639e-06, -5.1745e-08, 8.9874e-10, -6.605e-12),
    22: (99.0, -7.4002e-05, -3.3442e-06, 1.0685e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18, 9: 22}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-9")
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

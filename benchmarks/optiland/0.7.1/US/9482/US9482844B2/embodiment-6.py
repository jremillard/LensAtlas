"""US9482844B2/embodiment-6: miniature camera lens, 5 elements, 3.64 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.64 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.249, None),  # 1: stop
    (1.406, 0.561, (1.544, 55.9)),
    (11.853, 0.045, None),
    (10.053, 0.232, (1.639, 23.5)),
    (2.672, 0.351, None),  # 5
    (7.328, 0.254, (1.639, 23.5)),
    (6.451, 0.406, None),
    (-5.182, 0.641, (1.544, 55.9)),
    (-1.063, 0.413, None),
    (-6.743, 0.3, (1.544, 55.9)),  # 10
    (1.349, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.7352, 1.6435e-01, -6.8628e-02, 1.8637e-01, -6.4475e-01, 1.0983e+00, -7.4882e-01, 0.0),
    3: (64.118, -3.3384e-01, 1.0205e+00, -1.4433e+00, 3.259e-01, 6.4899e-01, -4.9626e-01, 0.0),
    4: (31.545, -4.4848e-01, 1.6382e+00, -2.7616e+00, 2.0374e+00, -5.9971e-01, 0.0, 0.0),
    5: (-9.2753, -1.3656e-01, 7.8294e-01, -1.1927e+00, 8.7824e-01, -1.8173e-01, 0.0, 0.0),
    6: (-61.566, -3.3842e-01, 2.8456e-01, -5.9328e-01, 8.5305e-01, -3.9849e-01, 0.0, 0.0),
    7: (6.0243, -2.7236e-01, 1.6646e-01, -2.3628e-01, 2.4234e-01, -4.4512e-02, 0.0, 0.0),
    8: (5.7154, 5.258e-03, 2.3669e-02, -4.9586e-02, 3.0517e-02, -6.4053e-03, 1.685e-04, 0.0),
    9: (-2.4004, 6.2074e-02, -1.0718e-01, 1.5304e-01, -9.1117e-02, 2.4502e-02, -2.4199e-03, -5.286e-05),
    10: (7.6945, -1.1037e-01, 5.7341e-02, -1.1523e-02, 1.345e-03, -1.1138e-04, 6.4399e-06, 0.0),
    11: (-8.5802, -1.1139e-01, 6.0225e-02, -2.5976e-02, 7.5258e-03, -1.3864e-03, 1.4538e-04, -6.4852e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482844B2/embodiment-6")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

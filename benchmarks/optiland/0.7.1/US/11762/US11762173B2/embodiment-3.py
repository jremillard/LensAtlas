"""US11762173B2/embodiment-3: wide-angle lens, 5 elements, 0.85 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.85 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.992, 0.768, (1.526, 61.5)),  # 1
    (2.574, 0.602, None),
    (0.941, 0.22, (1.641, 19.5)),
    (1.079, 0.215, None),
    (INF, 0.053, None),  # 5: stop
    (6.551, 0.806, (1.7, 29.2)),
    (-0.722, 0.02, None),
    (1.113, 0.154, (1.641, 19.5)),
    (0.627, 0.503, None),
    (1.28, 0.626, (1.641, 19.5)),  # 10
    (2.241, 0.2, None),
    (INF, 0.08, (1.508, 64.2)),
    (INF, 0.097, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-26.581, 8.3732e-02, -2.8745e-02, 6.5652e-03, -8.6668e-04, 4.9505e-05, 0.0, 0.0),
    2: (2.5605, 3.3347e-01, -1.4129e-01, -1.7666e-01, 1.2223e-01, -1.9431e-02, 0.0, 0.0),
    3: (-3.3423, 5.0456e-01, -1.722e+00, 8.1107e+00, -3.0272e+01, 3.0184e+01, 0.0, 0.0),
    4: (-0.20526, 3.8739e-01, -4.1328e-01, 1.3294e+01, -5.9826e-01, -2.1619e+01, 0.0, 0.0),
    6: (42.275, 0.0, -3.4414e-01, -2.8684e+00, 1.3846e+01, 0.0, 0.0, 0.0),
    7: (-0.68545, 3.8158e-01, -1.7917e+00, 3.2222e+00, -3.3615e+00, 7.1968e-01, 3.7988e+00, 3.7471e-03),
    8: (-31.221, -2.0304e-01, -1.0408e+00, 1.178e+00, -1.8332e-01, -3.2662e+00, 0.0, 0.0),
    9: (-8.0509, -1.6909e-01, -1.3128e-01, -9.3849e-03, 3.8215e-01, -4.0394e-01, 1.3762e-01, 3.4611e-02),
    10: (-3.4596, -7.2611e-02, -1.2433e-01, 3.8112e-01, -4.0606e-01, 2.0618e-01, -4.8047e-02, 0.0),
    11: (0.27351, 2.3167e-01, -1.9086e+00, 3.3987e+00, -3.0023e+00, 1.4291e+00, -3.5013e-01, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11762173B2/embodiment-3")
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

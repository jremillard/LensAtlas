"""US10908391B2/embodiment-7: miniature camera lens, 4 elements, 2.43 mm, f/1.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 800.0
STOP = 3
EPD = 2.43 / 1.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.782, 0.618, (1.634, 20.4)),  # 1
    (3.724, 0.104, None),
    (INF, 0.324, None),  # 3: stop
    (6.269, 0.452, (1.634, 20.4)),
    (9.571, 0.266, None),  # 5
    (-2.146, 0.514, (1.634, 20.4)),
    (-1.345, 0.03, None),
    (1.164, 0.461, (1.634, 20.4)),
    (1.005, 0.6, None),
    (INF, 0.21, (1.508, 64.2)),  # 10
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-12.893, 2.2871e-01, -2.4028e-01, 2.1108e-01, -1.3519e-01, 5.5456e-02, -1.3529e-02, 0.0),
    2: (-90.0, 1.6683e-01, -4.0477e-01, 5.9157e-01, -5.7646e-01, 2.8573e-01, -5.573e-02, 0.0),
    4: (-22.139, -7.3375e-02, -1.5177e-01, 9.2074e-02, -1.5585e-01, 1.3923e-01, -4.7814e-02, 0.0),
    5: (3.3826, 5.4816e-02, -2.2642e-01, 2.1095e-01, -2.5098e-01, 1.4176e-01, -2.8793e-02, 0.0),
    6: (-0.44915, 4.0922e-01, -8.3288e-01, 1.2783e+00, -1.2795e+00, 6.4285e-01, -1.2488e-01, 0.0),
    7: (-7.7853, -3.3273e-01, 4.6037e-01, -4.5714e-01, 2.8179e-01, -9.7385e-02, 1.7012e-02, 0.0),
    8: (-1.0411, -3.8417e-01, 3.0207e-01, -2.6437e-01, 1.6999e-01, -6.6814e-02, 1.4253e-02, -1.2491e-03),
    9: (-1.0137, -3.41e-01, 1.8811e-01, -8.7294e-02, 2.709e-02, -4.9494e-03, 3.6576e-04, 7.2374e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908391B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

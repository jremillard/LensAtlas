"""US9366847B2/embodiment-5: miniature camera lens, 7 elements, 5.1 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.1 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.504, 0.604, (1.544, 55.9)),  # 1
    (98.192, 0.018, None),
    (INF, 0.032, None),  # 3: stop
    (2.846, 0.186, (1.639, 23.5)),
    (1.828, 0.162, None),  # 5
    (2.837, 0.26, (1.65, 21.5)),
    (2.658, 0.513, None),
    (-129.662, 0.9, (1.544, 55.9)),
    (-2.857, 0.566, None),
    (-2.049, 0.32, (1.634, 23.8)),  # 10
    (-3.696, 0.096, None),
    (-4.162, 0.4, (1.583, 30.2)),
    (-4.634, 0.087, None),
    (2.248, 1.342, (1.544, 55.9)),
    (1.85, 0.75, None),  # 15
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.9718, 1.6873e-02, 3.0216e-03, -5.2775e-04, 5.7967e-04, 2.9948e-04, -6.9806e-06, -7.6873e-05),
    2: (-20.0, -8.9806e-03, 1.9472e-02, -1.4533e-02, 6.7582e-03, 6.8475e-04, -3.2518e-03, 1.2185e-03),
    4: (-5.7326, -2.4494e-02, 7.1451e-03, -1.2511e-02, 8.0752e-03, -2.9358e-03, -7.6286e-04, 2.3142e-04),
    5: (-1.0, -3.177e-02, 8.3196e-03, -5.9567e-03, -2.549e-03, 6.2317e-03, -4.2257e-03, 9.6863e-04),
    6: (0.51555, -5.9388e-02, 2.9516e-02, -2.3594e-02, 1.6383e-02, -1.0052e-02, 5.593e-03, -1.0401e-03),
    7: (-0.25815, -6.9049e-02, 2.4276e-02, -1.3529e-02, 5.2102e-03, -1.3698e-04, 3.9368e-04, 1.0254e-04),
    8: (-1.0, -2.8863e-02, -4.2932e-03, -1.7619e-02, 2.8895e-02, -2.7156e-02, 1.1735e-02, -1.6835e-03),
    9: (-0.44231, -1.3631e-02, -2.4127e-02, 1.6044e-02, -8.3899e-03, 2.0384e-03, -2.2973e-04, 2.914e-05),
    10: (-0.50321, 8.4734e-02, -7.6811e-02, 4.4771e-02, -1.9403e-02, 6.0043e-03, -1.0345e-03, 6.6727e-05),
    11: (-12.251, 6.403e-02, -4.7353e-02, 2.1002e-02, -9.7513e-03, 3.012e-03, -4.7896e-04, 2.9759e-05),
    12: (-20.0, 1.0306e-01, -1.0804e-01, 6.9813e-02, -3.0504e-02, 7.9275e-03, -1.1124e-03, 6.4862e-05),
    13: (1.8773, -4.5589e-02, 1.0615e-02, 2.8774e-03, -1.031e-03, 1.0351e-04, -3.2345e-06, 2.5919e-08),
    14: (-10.0, -1.0325e-01, 2.0506e-02, -1.0636e-04, -4.2373e-04, 5.7518e-05, -3.1704e-06, 6.4419e-08),
    15: (-2.574, -5.5129e-02, 1.4051e-02, -2.4716e-03, 2.8356e-04, -2.1232e-05, 9.3736e-07, -1.8065e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366847B2/embodiment-5")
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

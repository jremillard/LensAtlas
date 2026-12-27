"""US9182572B2/embodiment-6: miniature camera lens, 5 elements, 3.01 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.01 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.156, None),  # 1: stop
    (1.28, 0.406, (1.544, 55.9)),
    (4.142, 0.272, None),
    (-1.836, 0.23, (1.65, 21.4)),
    (-6.686, 0.069, None),  # 5
    (1.492, 0.404, (1.544, 55.9)),
    (16.629, 0.432, None),
    (-0.694, 0.261, (1.65, 21.4)),
    (-1.092, 0.03, None),
    (1.105, 0.737, (1.583, 30.2)),  # 10
    (1.202, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9732, 5.0838e-03, 4.4778e-01, -2.7626e+00, 7.2442e+00, -9.4687e+00, 3.6142e+00, 0.0),
    3: (-10.565, -2.2468e-02, -1.3626e+00, 8.4128e+00, -3.4146e+01, 6.5373e+01, -4.703e+01, 0.0),
    4: (-1.2434, -1.4009e-01, -4.8567e-01, 3.6662e+00, -1.339e+01, 2.8719e+01, -1.8653e+01, -5.5276e+00),
    5: (11.862, -4.6611e-01, 4.6435e-01, 1.7298e+00, -4.0873e+00, 1.2621e+00, 1.0066e+01, -1.0116e+01),
    6: (-9.14, -1.0655e-01, -1.0257e-01, 6.4229e-01, -1.3236e+00, 1.0344e+00, -2.1051e-01, -8.0373e-02),
    7: (-99.0, 2.9093e-01, -9.1297e-01, 1.3135e+00, -1.1162e+00, 3.9951e-01, 4.0315e-02, -4.7085e-02),
    8: (-5.6877, 9.6013e-02, -7.0563e-01, 1.6624e+00, -1.7358e+00, 9.4865e-01, -2.6695e-01, 3.0336e-02),
    9: (-4.0981, 6.3184e-02, -4.8268e-01, 1.1195e+00, -1.0135e+00, 4.5875e-01, -1.0487e-01, 9.6954e-03),
    10: (-8.8871, -2.6442e-01, 2.2161e-01, -1.3279e-01, 5.3631e-02, -1.2915e-02, 1.663e-03, -8.8203e-05),
    11: (-5.2901, -1.3e-01, 7.968e-02, -3.8958e-02, 1.2383e-02, -2.4592e-03, 2.7276e-04, -1.2566e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182572B2/embodiment-6")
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

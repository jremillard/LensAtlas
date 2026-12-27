"""US10690886B2/embodiment-4: miniature camera lens, 7 elements, 4.43 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.43 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.487, None),  # 1: stop
    (1.768, 0.824, (1.545, 56)),
    (6.699, 0.038, None),
    (3.83, 0.25, (1.671, 19.3)),
    (2.751, 0.296, None),  # 5
    (21.908, 0.25, (1.671, 19.3)),
    (9.816, 0.106, None),
    (4.508, 0.417, (1.544, 56)),
    (7.053, 0.231, None),
    (5.398, 0.28, (1.671, 19.3)),  # 10
    (2.512, 0.14, None),
    (9.56, 0.656, (1.566, 37.4)),
    (-1.313, 0.264, None),
    (-5.062, 0.35, (1.534, 55.9)),
    (1.518, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.38719, 3.6811e-03, 5.2908e-03, -1.1054e-03, -8.2032e-03, 7.5217e-03, -2.7615e-03, 0.0, 0.0, 0.0),
    3: (19.898, -1.3835e-01, 1.5839e-01, -1.3589e-01, 7.6065e-02, -2.8576e-02, 4.3495e-03, 0.0, 0.0, 0.0),
    4: (0.13726, -1.4276e-01, 1.3585e-01, -5.4856e-02, 7.3422e-03, 6.8379e-03, -2.2532e-03, 0.0, 0.0, 0.0),
    5: (-0.46638, -2.4827e-02, -5.4518e-02, 1.4495e-01, -1.4692e-01, 6.178e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-50.0, 1.0671e-02, -4.4205e-02, -1.1498e-01, 3.6024e-01, -5.3363e-01, 3.9783e-01, -1.085e-01, 0.0, 0.0),
    7: (-90.0, -7.3701e-03, -5.1361e-02, 1.4938e-01, -3.3646e-01, 4.3669e-01, -2.8185e-01, 7.9472e-02, 0.0, 0.0),
    8: (-25.743, -8.0783e-02, 5.1805e-02, -1.7962e-01, 2.859e-01, -2.2934e-01, 7.4728e-02, 0.0, 0.0, 0.0),
    9: (27.395, -1.3576e-01, 1.1761e-01, -2.2085e-01, 1.0141e-01, 6.5838e-02, -8.136e-02, 2.2782e-02, 0.0, 0.0),
    10: (2.5969, -3.0139e-01, 2.6963e-01, 2.9033e-02, -6.2403e-01, 7.421e-01, -3.5359e-01, 6.1513e-02, 0.0, 0.0),
    11: (-22.336, -2.1484e-01, 1.864e-01, -2.2192e-02, -1.9879e-01, 1.9217e-01, -6.9868e-02, 9.0328e-03, 0.0, 0.0),
    12: (-6.6488, -7.8695e-02, -9.619e-02, 3.4799e-01, -5.3635e-01, 4.5255e-01, -2.3778e-01, 7.9851e-02, -1.5622e-02, 1.3272e-03),
    13: (-6.2515, -7.1522e-02, 8.0377e-02, -1.2542e-01, 1.1221e-01, -5.7559e-02, 1.9204e-02, -4.1884e-03, 5.3223e-04, -2.9276e-05),
    14: (1.9778, -9.2927e-02, 1.7214e-03, -2.8599e-03, 1.5391e-02, -7.6393e-03, 1.5659e-03, -1.4288e-04, 3.9784e-06, 7.5321e-08),
    15: (-10.544, -8.4773e-02, 2.522e-02, -2.6664e-03, -2.0361e-03, 1.2195e-03, -3.3257e-04, 5.1302e-05, -4.2858e-06, 1.4956e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690886B2/embodiment-4")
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

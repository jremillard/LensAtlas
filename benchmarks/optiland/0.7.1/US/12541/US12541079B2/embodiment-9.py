"""US12541079B2/embodiment-9: miniature camera lens, 3 elements, 1.06 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.06 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.005, None),  # 1: stop
    (1.284, 0.239, (1.741, 27.8)),
    (-1.4665, 0.125, None),
    (-0.3023, 0.163, (1.686, 18.4)),
    (-0.3834, 0.03, None),  # 5
    (1.3668, 0.194, (1.697, 16.3)),
    (1.7425, 0.085, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.591, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.03478, 5.656424e+00, -2.3359252e+02, 3.9003831e+03, -2.2419488e+04, -2.7056704e+05, 5.4815078e+06, -3.8146758e+07, 1.2308706e+08, -1.5315108e+08),
    3: (1.22366, 9.5698901e+00, -4.1659217e+02, 9.1005994e+03, -1.1815637e+05, 8.8186801e+05, -3.3298987e+06, 3.1716701e+06, 1.4895768e+07, -3.3155415e+07),
    4: (-3.15757, 1.1579432e+01, -2.6736572e+02, 4.1694856e+03, -4.4700838e+04, 3.5364634e+05, -1.8943629e+06, 6.1781923e+06, -1.0972006e+07, 8.1439933e+06),
    5: (-2.16634, 3.5833422e+01, -9.9113849e+02, 1.7577692e+04, -2.0641587e+05, 1.6072497e+06, -8.0843477e+06, 2.4984746e+07, -4.2933677e+07, 3.1337243e+07),
    6: (-2.30532, 2.6908721e+01, -8.1132627e+02, 1.4539675e+04, -1.6987533e+05, 1.3032408e+06, -6.5299126e+06, 2.0663961e+07, -3.7823159e+07, 3.0716561e+07),
    7: (-2.70719, 3.7215202e+00, -3.981544e+01, 2.1617827e+02, -9.9488929e+02, 4.5544527e+03, -2.2778001e+04, 7.816531e+04, -1.3223727e+05, 8.3159108e+04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541079B2/embodiment-9")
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

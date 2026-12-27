"""US9335511B2/embodiment-3: miniature camera lens, 5 elements, 4.16 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.16 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.436, 0.64, (1.544, 56.1)),  # 1: stop
    (6.63, 0.08, None),
    (3.358, 0.27, (1.632, 23.4)),
    (1.706, 0.45, None),
    (13.188, 0.48, (1.544, 56.1)),  # 5
    (-3.79, 0.22, None),
    (-1.061, 0.33, (1.614, 25.6)),
    (-1.207, 0.28, None),
    (4.924, 0.96, (1.544, 56.1)),
    (1.883, 0.17, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.04734, 1.039e-02, 9.817e-03, 1.128e-02, -3.62e-03, 3.154e-03, 1.005e-02),
    2: (0.0, -1.48e-01, 3.499e-01, -4.657e-01, 4.167e-01, -1.825e-01, -9.593e-11),
    3: (0.0, -2.849e-01, 4.791e-01, -5.55e-01, 4.056e-01, -1.943e-01, 7.842e-11),
    4: (1.916, -1.879e-01, 2.221e-01, -1.494e-01, -3.436e-02, 3.671e-02, 5.422e-11),
    5: (0.0, -5.424e-02, 1.372e-02, -1.117e-01, 1.591e-01, -7.781e-02, -6.676e-03),
    6: (0.0, 2.355e-02, 1.825e-02, -9.312e-02, 9.1e-02, -3.215e-02, -2.116e-03),
    7: (-3.555, 3.317e-02, 6.449e-02, -2.497e-02, 1.728e-02, -2.03e-02, 5.935e-03),
    8: (-3.212, -3.105e-02, 5.708e-02, 1.093e-02, -6.751e-03, -3.138e-03, 1.104e-03),
    9: (-17.56, -1.831e-01, 9.539e-02, -3.645e-02, 1.111e-02, -1.95e-03, 1.375e-04),
    10: (-8.176, -7.204e-02, 2.713e-02, -8.822e-03, 1.803e-03, -2.12e-04, 1.069e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335511B2/embodiment-3")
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
# From surface 10, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[9:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

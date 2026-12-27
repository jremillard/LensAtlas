"""US10520705B2/embodiment-2: miniature camera lens, 6 elements, 5.45 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.45 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.695, None),  # 1: stop
    (1.897, 0.909, (1.545, 56.1)),
    (7.462, 0.131, None),
    (10.489, 0.2, (1.671, 19.3)),
    (4.515, 0.337, None),  # 5
    (INF, 0.158, None),
    (15.703, 0.369, (1.614, 26)),
    (12.615, 0.306, None),
    (9.984, 0.403, (1.607, 26.6)),
    (9.176, 0.49, None),  # 10
    (22.072, 0.683, (1.544, 56)),
    (-2.037, 0.332, None),
    (-4.932, 0.455, (1.534, 55.9)),
    (2.043, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.578, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.024993, -3.9718e-03, 1.2075e-02, -1.0264e-02, 4.0559e-03, -1.0676e-04, -2.1422e-04, 0.0, 0.0, 0.0),
    3: (17.623, -4.2427e-02, -2.1055e-03, 4.8299e-02, -5.0679e-02, 2.2009e-02, -3.606e-03, 0.0, 0.0, 0.0),
    4: (45.181, -1.0867e-01, 1.1862e-01, -4.0954e-02, -1.476e-02, 1.6326e-02, -3.5173e-03, 0.0, 0.0, 0.0),
    5: (6.1054, -6.8062e-02, 9.3591e-02, -2.508e-02, -1.3831e-02, 1.0253e-02, 0.0, 0.0, 0.0, 0.0),
    7: (-65.993, -7.712e-02, 5.807e-02, -7.3146e-02, 4.752e-02, -1.8856e-02, 2.9777e-03, 0.0, 0.0, 0.0),
    8: (34.429, -9.9868e-02, 5.794e-02, -2.1849e-02, -4.1952e-02, 5.4847e-02, -2.7289e-02, 5.0562e-03, 0.0, 0.0),
    9: (-5.903, -1.2463e-01, 5.9295e-02, -2.6985e-02, 4.7629e-03, 1.6534e-03, -1.4552e-03, 2.4072e-04, 0.0, 0.0),
    10: (-10.671, -1.0347e-01, 3.6231e-02, -1.4482e-02, 6.5773e-03, -1.8098e-03, 2.6477e-04, -1.7035e-05, 0.0, 0.0),
    11: (45.281, 2.8818e-03, -2.8012e-02, 9.6762e-03, -1.5745e-03, -2.8573e-04, 2.4537e-04, -5.5781e-05, 5.5494e-06, -2.0819e-07),
    12: (-5.9073, 1.9962e-02, -2.7583e-02, 1.4069e-02, -4.0048e-03, 7.5039e-04, -9.5578e-05, 7.5288e-06, -2.9182e-07, 2.8827e-09),
    13: (-3.2001, -1.0585e-01, 4.1257e-02, -6.1809e-03, 2.7194e-04, 4.1515e-05, -7.0362e-06, 4.4634e-07, -1.3066e-08, 1.3654e-10),
    14: (-12.56, -7.3112e-02, 3.1577e-02, -9.5385e-03, 1.9491e-03, -2.7237e-04, 2.5253e-05, -1.4611e-06, 4.7437e-08, -6.604e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-2")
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

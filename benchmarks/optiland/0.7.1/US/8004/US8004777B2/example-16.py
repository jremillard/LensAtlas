"""US8004777B2/example-16: miniature camera lens, 4 elements, 5.59 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.59 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (5.013, 1.682, (1.5891, 61.1)),
    (-3.803, 0.059, None),
    (5.776, 0.727, (1.7847, 26.3)),
    (2.255, 0.796, None),  # 5
    (-20.803, 2.209, (1.5305, 55.7)),
    (-2.08, 0.28, None),
    (4.289, 0.807, (1.5305, 55.7)),
    (1.416, 1.0, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.304034, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-15.6962, 8.70084e-03, -6.06257e-03, 1.02547e-03, -2.52792e-04, 0.0),
    3: (-9.14744, -1.73443e-02, 1.42694e-03, -4.40464e-04, -8.9903e-06, 0.0),
    4: (-2.32448, -1.84601e-02, 5.12846e-03, -7.23612e-04, 6.38472e-05, 0.0),
    5: (-3.28527, -3.44233e-03, 4.69805e-03, -8.20006e-04, 8.16849e-05, 0.0),
    6: (28.4835, 9.09231e-04, -4.58729e-03, 2.09311e-03, -2.52628e-04, 0.0),
    7: (-1.58784, 1.19636e-03, 5.04717e-04, -5.86183e-04, 2.06283e-04, -1.71318e-05),
    8: (-25.615, -5.12895e-02, 1.08607e-02, -1.00092e-03, 4.72232e-05, -9.42026e-07),
    9: (-3.81552, -3.08506e-02, 5.72495e-03, -6.73766e-04, 4.33641e-05, -1.10541e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8004777B2/example-16")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

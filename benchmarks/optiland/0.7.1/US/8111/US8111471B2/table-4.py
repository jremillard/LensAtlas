"""US8111471B2/table-4: miniature camera lens, 5 elements, 2.73 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.73 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.863, 0.227, (1.514, 58.1)),  # 1: stop
    (INF, 0.3, (1.474, 56.4)),
    (INF, 0.05, (1.54, 33)),
    (1.829, 0.492, None),
    (-1.423, 0.462, (1.5264, 53.8)),  # 5
    (-1.427, 0.374, None),
    (1.389, 0.093, (1.514, 58.1)),
    (INF, 0.3, (1.6492, 29.9)),
    (INF, 0.128, (1.514, 58.1)),
    (0.925, 0.265, None),  # 10
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.212604, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.45502, -5.4218e-02, 1.5189e-01, -1.0462e+00, 1.4234e+00, 0.0, 0.0),
    4: (8.8425, 7.312e-02, 3.7798e-01, -1.8936e+00, 8.4286e+00, 0.0, 0.0),
    5: (1.2639, -4.0123e-01, -4.663e-01, 1.3767e-02, 4.0622e+00, -3.4594e+01, 7.5112e+01),
    6: (1.6071, -5.0002e-01, 7.9076e-01, -8.2493e-01, 9.7876e-02, 7.765e-01, 5.8826e-01),
    7: (-9.2483, -5.5329e-01, 3.2538e-01, -3.0038e-03, -4.8565e-02, 1.1385e-02, 0.0),
    10: (-5.0854, -2.1838e-01, 1.091e-01, -5.3425e-02, 1.5874e-02, -1.9058e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8111471B2/table-4")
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

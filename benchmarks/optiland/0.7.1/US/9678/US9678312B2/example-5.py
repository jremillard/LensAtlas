"""US9678312B2/example-5: wide-angle lens, 7 elements, 3.11 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.11 / 1.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.7833, 0.8, (1.7725, 49.6)),  # 1
    (3.7151, 3.1899, None),
    (21.3644, 1.8698, (1.95906, 17.47)),
    (-21.3644, 0.55, None),
    (220.0266, 2.3713, (1.755, 52.32)),  # 5
    (-7.7251, -0.0499, None),
    (INF, 0.5633, None),  # 7: stop
    (-7.2439, 0.8777, (1.95906, 17.47)),
    (17.5828, 0.6134, None),
    (-130.5511, 2.4601, (1.8061, 40.93)),  # 10
    (-5.4359, 0.1099, None),
    (6.5358, 3.6536, (1.618, 63.33)),
    (-9.0568, 1.716, None),
    (-4.9511, 0.7299, (1.95906, 17.47)),
    (-15.6548, 0.4496, None),  # 15
    (INF, 1.62, (1.5168, 64.2)),
    (INF, 0.2999, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 1.496616e-03, -8.7668176e-03, 8.7574827e-03, -6.3226276e-03, 1.8368227e-03, -3.3370826e-04, 3.0782785e-04, -2.0306272e-04, 3.8711819e-05),
    11: (0.0, 9.7795278e-04, -3.6607876e-03, 3.3265545e-03, -1.9488205e-03, 3.664982e-04, 7.0645874e-05, -2.4195792e-05, -8.3116393e-06, 2.2582359e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9678312B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))

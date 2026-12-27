"""US9615008B2/example-2: wide-angle lens, 8 elements, 3.51 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 3.51 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.7657, 0.8, (1.6968, 55.53)),  # 1
    (3.83, 1.2, None),
    (10.8644, 0.8, (1.755, 52.32)),
    (3.3704, 1.36, None),
    (-49.6642, 1.92, (1.92286, 18.9)),  # 5
    (-7.7781, 0.77, None),
    (-68.5705, 0.8, (1.92286, 18.9)),
    (8.6612, 0.2, None),
    (4.199, 2.2, (1.58913, 61.15)),
    (-4.3806, 1.47, None),  # 10
    (INF, 1.94, None),  # 11: stop
    (-48.5595, 1.73, (1.834, 37.16)),
    (-6.0404, 0.5, None),
    (-3.3719, 0.8, (1.92286, 18.9)),
    (-7.9233, 0.11, None),  # 15
    (19.1003, 1.8, (1.741, 52.64)),
    (-20.8674, 0.5, None),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 1.56, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.303937, 4.9138049e-04, -3.5241245e-04, 6.2619988e-05, -7.1481101e-06),
    10: (-1.98426856, -1.9279385e-03, -4.0366994e-05, 9.0237765e-06, -2.516951e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9615008B2/example-2")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))

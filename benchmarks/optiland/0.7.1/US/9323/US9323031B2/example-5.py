"""US9323031B2/example-5: wide-angle lens, 7 elements, 2.15 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 2.15 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.0243, 1.07, (1.7433, 49.33)),  # 1
    (3.716, 1.34, None),
    (9.0069, 0.7, (1.7725, 49.6)),
    (2.4739, 1.09, None),
    (18.5848, 2.41, (1.92286, 18.9)),  # 5
    (-18.5848, 0.86, None),
    (6.399, 1.11, (1.92286, 18.9)),
    (3.2922, 0.11, None),
    (4.0, 2.69, (1.67003, 47.23)),
    (-4.0, 0.14, None),  # 10
    (INF, 1.48, None),  # 11: stop
    (5.1132, 2.33, (1.497, 81.54)),
    (-5.1132, 0.14, None),
    (-3.748, 0.94, (1.92286, 18.9)),
    (-7.0196, 0.5, None),  # 15
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.42, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.395734e-03, -1.069373e-04, 1.248318e-06, 3.313107e-09),
    2: (0.0, 4.68493e-03, 2.226284e-04, 5.818162e-05, -7.383476e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323031B2/example-5")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))

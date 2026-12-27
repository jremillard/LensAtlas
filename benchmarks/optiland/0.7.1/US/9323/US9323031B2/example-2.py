"""US9323031B2/example-2: wide-angle lens, 7 elements, 2.14 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 2.14 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.6153, 1.0, (1.79999, 48)),  # 1
    (3.346, 1.49, None),
    (-214748.3648, 1.28, (1.79979, 48.02)),
    (3.0602, 1.48, None),
    (16.9089, 2.11, (1.95, 18.74)),  # 5
    (-16.9089, 0.1, None),
    (4.3159, 0.8, (1.94999, 17.64)),
    (2.8027, 0.21, None),
    (3.4472, 2.26, (1.51796, 67.2)),
    (-3.4472, 0.1, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (5.5796, 2.15, (1.5519, 72.02)),
    (-5.5796, 0.38, None),
    (-2.8027, 0.8, (1.94999, 17.64)),
    (-4.3159, 0.5, None),  # 15
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.41, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 2.835869e-02, -7.974517e-02, 1.830611e-01, -1.951829e-01, 9.658056e-02, -6.151822e-03, -1.438543e-02, 5.5266e-03, -6.729285e-04, -3.712928e-05, 1.083675e-04, -3.057006e-05, -1.751666e-06, -4.172923e-06, -6.594628e-07, 2.880725e-06, -1.05029e-06, 1.138759e-07),
    4: (0.0, 3.18682e-02, -1.377819e-01, 6.484797e-01, -1.865274e+00, 3.507128e+00, -4.000801e+00, 2.343891e+00, -2.406158e-01, -3.037823e-01, -1.070423e-01, 1.897931e-01, -3.874901e-02, 3.313051e-02, -6.370088e-02, 3.575589e-02, -6.496675e-03, -4.493069e-04, 1.948368e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323031B2/example-2")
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

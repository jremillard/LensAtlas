"""Camera lens, 3 elements, 5.83 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-5.10685, -0.085084519, 0.013805938, 0.0012285089, 0.00077078745, -0.00026802678),
    5: (-1.0, 0.0024149207, -0.0023264192, 0.0016797172, 1.6064767e-06, 5.4462375e-06),
    6: (15.6869, -0.022045978, 0.0058080814, -0.00068116022, -6.0302413e-06, -5.6936882e-08),
    7: (-8.107814, -0.017520637, 0.0017388231, -0.00011586868, 2.4059919e-06, 4.3070062e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.701, 1.05, 1.48749),
    (59.221, 1.278, None),
    (-2.15, 1.394, 1.50914),
    (-1.396, 0.1, None),  # 5
    (-22.638, 1.996, 1.58385),
    (2.906, 0.85, None),
    (INF, 0.5, 1.5168),
    (INF, 0.65, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7064905B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

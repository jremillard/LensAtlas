"""Wide-angle lens with a diffractive surface, 3 elements, 5.0641 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00042526, 1.6151e-05, -5.0518e-07, 2.5832e-08),
    5: (0.0, 0.00077318, -7.6264e-07, -4.8296e-06, 4.854e-07),
    8: (0.0, -4.8301e-08, 9.6326e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.5281, 1.4618, 1.49241),  # 1
    (3.1543, 7.0181, None),
    (INF, 1.2414, None),
    (22.9365, 3.4949, 1.49241),
    (-5.821, 1.3572, None),  # 5
    (10.4847, 3.3788, 1.49241),
    (INF, 0.0, 1001.0),
    (-65590.0, 1.1393, None),
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),  # 10
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),
    (INF, 0.7991, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-5")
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

"""Wide-angle lens for a simple camera, 2 elements, 24 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.390483, -0.000177021, -2.2604e-06, -2.49201e-07, 7.30334e-09, 0.0, 0.0),
    2: (-0.7312, 0.000159045, 3.2184e-05, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.00232466, 0.00013031, -0.000157243, 3.44983e-05, -4.18476e-06, 1.50329e-07),
    5: (0.0, -0.000425059, -5.21314e-05, 6.6103e-06, -1.0372e-06, 6.6985e-08, -1.94521e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.19585, 2.015, 1.493777),  # 1
    (9.288639, 1.552, None),
    (INF, 2.181, None),
    (-5.33792, 2.436, 1.594949),
    (-6.241071, 17.6, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5689376A/table-6")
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
out["front_focus"] = None  # this program cannot calculate it
print(json.dumps(out))

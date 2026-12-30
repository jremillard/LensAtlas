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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.9855269, 0.0002975986, -1.802293e-05, 5.067433e-06, -2.582161e-07, -5.338952e-09, 7.213138e-10, 3.634665e-11, -2.374518e-12),
    2: (2.5571032, 0.001026159, 0.0002197372, -3.899092e-05, 5.965716e-07, 1.958292e-06, -2.254705e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.272071, 2.85, 1.493777),  # 1
    (7.736531, 1.7, None),
    (INF, 1.764, None),
    (-7.93827, 2.0, 1.493777),
    (-5.37793, 21.12, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5689376A/table-7")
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

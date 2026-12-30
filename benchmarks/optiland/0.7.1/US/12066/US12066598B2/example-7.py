"""Camera lens, 12 elements, 20.51 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 11.0865

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 2.43759e-05, -2.41897e-08, 1.11961e-09, -1.07335e-11, 3.35241e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.207, 1.57, 1.48749),  # 1
    (17.164, 7.36, None),
    (68.945, 1.5, 1.48749),
    (21.981, 14.04, None),
    (28.19, 6.15, 1.90043),  # 5
    (-24.474, 1.0, 1.8),
    (-425.753, 6.35, None),
    (INF, 1.85, None),
    (81.838, 1.37, 1.7725),
    (-2397.97, 3.06, None),  # 10
    (-20.494, 1.0, 1.85478),
    (32.211, 2.71, 1.497),
    (-77.068, 0.33, None),
    (153.315, 3.46, 1.58313),
    (-44.555, 0.78, None),  # 15
    (116.756, 4.56, 1.8515),
    (-32.391, 1.5, None),
    (-73.624, 1.74, 1.83481),
    (-45.53, 10.5, None),
    (-23.824, 1.57, 1.57501),  # 20
    (-58.211, 1.57, 1.72916),
    (-45.493, 11.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12066598B2/example-7")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=46.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

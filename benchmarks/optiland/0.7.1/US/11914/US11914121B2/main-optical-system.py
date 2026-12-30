"""Camera lens, 8 elements, 51.46 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -2.77448e-06, -3.60131e-10, -1.23803e-11, 4.76619e-14, -6.88926e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (80.741, 3.92, 1.7725),  # 1
    (-851.47, 0.15, None),
    (28.94, 6.73, 1.83481),
    (53.453, 1.56, None),
    (81.904, 3.28, 1.72047),  # 5
    (18.258, 7.54, None),
    (INF, 5.08, None),
    (-27.317, 1.39, 1.738),
    (29.595, 8.79, 1.881),
    (-31.996, 2.12, None),  # 10
    (-21.263, 2.52, 1.72047),
    (-82.521, 0.15, None),
    (723.827, 7.1, 1.59522),
    (-28.93, 0.15, None),
    (625.332, 4.12, 1.7725),  # 15
    (-56.842, 39.81, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11914121B2/main-optical-system")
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

"""US7952813B2/table-9: zoom lens, 6 elements, 6.45 to 19.35 mm, f/3.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9, d11
    1: (6.45, 3.1, 12.77, 4.51, 2.78),
    2: (10.85, 4.1, 5.53, 9.32, 1.9),
    3: (19.35, 5.8, 0.3, 16.47, 1.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.4409e-04, -1.8974e-06, -2.5861e-07, 2.2287e-08),
    4: (0.0, -2.6934e-04, -1.1659e-05, -6.7269e-08, 1.7042e-09),
    8: (0.0, 6.0799e-05, -1.8751e-04, -4.1067e-05, 4.8219e-06),
    9: (0.0, 4.201e-03, -1.0048e-04, 2.1174e-05, 2.5633e-07),
    10: (0.0, 4.5177e-04, -5.3144e-05, 4.9966e-06, -1.0826e-07),
    11: (0.0, 9.7248e-04, -1.4316e-04, 1.0781e-05, -2.294e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (44.708, 0.86, (1.883, 40.8)),  # 1: stop
        (5.594, 1.26, None),
        (9.805, 1.79, (1.60641, 27.2)),
        (-431.893, d4, None),
        (4.959, 1.67, (1.883, 40.8)),  # 5
        (-9.114, 0.65, (1.80518, 25.4)),
        (14.146, 0.7, None),
        (11.369, 0.5, (1.60641, 27.2)),
        (4.649, d9, None),
        (16.718, 1.93, (1.54358, 55.7)),  # 10
        (-41.284, d11, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.576908, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7952813B2/table-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

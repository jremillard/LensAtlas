"""US7961405B2/example-3: zoom lens, 7 elements, 3.71 to 23.15 mm, f/2.78 to 7.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (3.71, 2.78, 38.97, 16.23, 3.28, 3.22),
    2: (10.66, 4.56, 19.98, 3.9, 11.29, 3.13),
    3: (23.15, 7.06, 9.5, 0.35, 25.53, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (34.1214, 3.60248e-05, 2.28003e-06, -2.851e-08, 8.30706e-11),
    2: (-2.20877, 1.19532e-03, -1.2175e-05, 4.66646e-07, -9.65086e-09),
    5: (-0.223151, -2.8175e-04, -6.44104e-06, 3.80085e-07, -2.73024e-08),
    14: (-45.4734, -2.90735e-04, -1.54413e-05, 1.3878e-06, -3.65759e-08),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-51.261, 1.05, (1.84954, 40.1)),  # 1
        (5.402, 1.69, None),
        (9.249, 1.7, (2.14352, 17.8)),
        (15.787, d4, None),
        (5.835, 1.56, (1.84954, 40.1)),  # 5
        (44.039, 0.2, None),
        (7.665, 1.1, (1.804, 46.6)),
        (-29.253, 0.4, (2.00069, 25.5)),
        (4.515, 0.82, None),
        (39.55, 0.9, (1.7725, 49.6)),  # 10
        (-12.53, 0.5, None),
        (INF, 0.0, None),  # 12: stop
        (INF, d13, None),
        (-38.095, 1.7, (1.7433, 49.3)),
        (-12.928, d15, None),  # 15
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7961405B2/example-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

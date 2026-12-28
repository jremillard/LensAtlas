"""US8724231B2/example-3: zoom lens, 13 elements, 5.18 to 78.22 mm, f/3.07 to 6.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d22, d24, d26, d28
    1: (5.18, 3.07, 33.59, 0.5, 5.28, 13.95, 0.85, 6.72, 5.84, 2.387421),
    2: (22.0, 4.84, 8.89, 9.2, 4.8, 2.68, 12.1, 3.77, 8.81, 2.396311),
    3: (78.22, 6.46, 2.52, 15.87, 4.8, 0.3, 14.49, 10.57, 1.94, 2.432481),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.495519, -1.74245e-04, -9.8766e-06, 2.61017e-07, -1.56231e-08),
    15: (-0.455464, -1.03451e-04, -5.23921e-07, -2.56549e-09, 0.0),
    16: (-0.14248, 1.02387e-04, 0.0, 0.0, 0.0),
    25: (0.0, -1.56104e-04, 1.29154e-07, -8.67868e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (34.092, 1.1, (1.84666, 23.8)),  # 1
        (19.352, 4.94, (1.497, 81.5)),
        (245.625, 0.1, None),
        (21.016, 3.15, (1.7725, 49.6)),
        (103.274, d5, None),  # 5
        (86.233, 1.05, (1.84954, 40.1)),
        (6.606, 3.12, None),
        (-15.055, 0.6, (2, 40)),
        (12.951, 0.1, None),
        (12.063, 2.16, (1.94595, 18)),  # 10
        (-35.833, d11, None),
        (INF, 4.96, None),
        (-15.308, 0.6, (1.51633, 64.1)),
        (-41.341, d14, None),
        (7.569, 2.96, (1.55332, 71.7)),  # 15
        (-24.486, 1.0, None),
        (INF, 1.0, None),  # 17: stop
        (10.632, 0.6, (1.84666, 23.8)),
        (5.868, 1.41, None),
        (9.638, 3.56, (1.60342, 38)),  # 20
        (-9.408, 0.6, (1.8061, 33.3)),
        (715.065, d22, None),
        (-30.828, 0.7, (1.7725, 49.6)),
        (19.534, d24, None),
        (10.933, 3.46, (1.48749, 70.2)),  # 25
        (-16.828, d26, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8724231B2/example-3")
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

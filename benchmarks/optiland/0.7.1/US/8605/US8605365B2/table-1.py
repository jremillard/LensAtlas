"""US8605365B2/table-1: zoom lens, 8 elements, 2.7 to 7.95 mm, f/1.34 to 2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.7, 1.34, 64.6, 17.854, 9.127, 5.308378),
    2: (7.95, 2.23, 21.5, 2.641, 1.46, 12.975834),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.635e-04, -1.173e-06, -1.748e-08, 4.079e-09),
    12: (0.0, 3.33e-04, 3.415e-06, -2.685e-07, 1.372e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (19.143, 1.0, (1.7725, 49.6)),  # 1
        (10.087, 3.644, None),
        (31.282, 0.9, (1.801, 35)),
        (7.753, 5.174, None),
        (-15.674, 1.143, (1.48749, 70.2)),  # 5
        (14.423, 2.79, (1.84666, 23.8)),
        (-590.171, d7, None),
        (INF, d8, None),  # 8: stop
        (8.751, 3.3, (1.618, 63.4)),
        (17.702, 0.3, None),  # 10
        (12.445, 3.5, (1.58636, 60.9)),
        (-17.936, 0.5, None),
        (-96.517, 0.9, (1.7552, 27.5)),
        (6.544, 5.0, (1.48749, 70.2)),
        (-13.706, 1.0, None),  # 15
        (INF, 2.0, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8605365B2/table-1")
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

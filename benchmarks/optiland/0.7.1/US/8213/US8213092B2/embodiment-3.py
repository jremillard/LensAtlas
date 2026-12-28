"""US8213092B2/embodiment-3: zoom lens, 8 elements, 4.6 to 34.8 mm, f/2.06 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.6, 2.06, 35.67, 23.62, 1.32, 4.45, 2.01),
    2: (17.75, 3.83, 12.32, 2.53, 10.7, 6.79, 5.93),
    3: (34.8, 7.0, 6.35, 1.11, 13.95, 22.58, 2.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-102.46, -5.95762e-08, -1.59125e-06, 2.18339e-08, -6.54406e-11),
    2: (-1.37079, 3.17924e-04, -9.03382e-07, -1.05501e-07, 1.83889e-09),
    6: (-0.0329727, -8.51747e-05, -5.47206e-07, -1.00077e-08, -1.23893e-09),
    7: (-5281810.0, -4.86617e-05, -2.25856e-06, 5.22847e-08, -2.81583e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-49.193, 1.0, (1.84862, 40)),  # 1
        (6.764, 2.69, None),
        (13.411, 1.8, (1.92286, 18.9)),
        (32.05, d4, None),
        (INF, -0.6, None),  # 5: stop
        (9.501, 2.2, (1.84862, 40)),
        (35732.396, 0.38, None),
        (8.427, 2.4, (1.7432, 49.3)),
        (-11.098, 0.9, (2.0033, 28.3)),
        (5.837, 1.3, None),  # 10
        (25.654, 1.4, (1.7725, 49.6)),
        (-16.14, 0.0, None),
        (INF, d13, None),
        (INF, 0.1, None),
        (-106.989, 0.65, (1.883, 40.8)),  # 15
        (35.455, d16, None),
        (15.245, 1.8, (1.7725, 49.6)),
        (-133.537, d18, None),
        (INF, 1.3, (1.51633, 64.1)),
        (INF, 0.64, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8213092B2/embodiment-3")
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

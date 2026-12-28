"""US8264780B2/table-21: zoom lens, 11 elements, 3.62 to 35 mm, f/3.2 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d22, d26
    1: (3.62, 3.2, 43.4, 0.34, 8.446, 3.764, 1.961, 0.590272),
    2: (13.0, 4.6, 12.4, 8.655, 3.414, 7.229, 3.622, 0.591311),
    3: (35.0, 4.5, 4.6, 15.168, 1.0, 8.346, 1.714, 0.58741),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.986e-04, -1.292e-04, 2.085e-05, -6.747e-06),
    12: (0.0, -1.518e-03, 1.051e-04, -6.093e-05, 0.0),
    14: (-1.0, -5.127e-04, 1.721e-04, -1.848e-05, 0.0),
    15: (0.0, 2.027e-04, 4.308e-05, -1.203e-05, 0.0),
    21: (0.0, -9.038e-04, -1.318e-04, 1.302e-06, 0.0),
    22: (0.0, -1.126e-03, -2.269e-04, 6.45e-06, -6.082e-08),
}  # fmt: skip


def rows(d6, d12, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (24.553, 0.65, (1.90366, 31.3)),  # 1
        (14.535, 0.218, None),
        (16.021, 1.847, (1.497, 81.6)),
        (112.7, 0.07, None),
        (15.654, 2.012, (1.59282, 68.6)),  # 5
        (-329.969, d6, None),
        (-94.994, 0.58, (1.883, 40.8)),
        (3.482, 1.345, None),
        (18.025, 0.5, (1.7725, 49.6)),
        (5.288, 0.072, None),  # 10
        (5.349, 0.94, (2.00178, 19.3)),
        (14.448, d12, None),
        (INF, 0.5, None),  # 13: stop
        (6.367, 1.0, (1.58989, 66.8)),
        (-29.985, 0.072, None),  # 15
        (4.266, 1.52, (1.48749, 70.4)),
        (-3.567, 0.5, (1.834, 37.3)),
        (-6.677, 0.07, None),
        (5.292, 0.5, (1.90366, 31.3)),
        (2.635, d20, None),  # 20
        (9.613, 1.1, (1.54358, 55.7)),
        (46.13, d22, None),
        (INF, 0.35, (1.5168, 64.2)),
        (INF, 0.51, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8264780B2/table-21")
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

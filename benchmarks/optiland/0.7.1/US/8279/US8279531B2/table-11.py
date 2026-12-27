"""US8279531B2/table-11: zoom lens, 9 elements, 5.06 to 22.06 mm, f/3.42 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (5.06, 3.42015, 40.1023, 17.0557, 3.6, 2.6, 0.378154),
    2: (10.9688, 5.33715, None, 8.0561, 5.5359, 9.6637, 0.364351),
    3: (22.0602, 6.09987, None, 0.9, 12.7897, 9.566, 0.378749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.01669e-04, 6.67457e-06, -5.20404e-08, 0.0),
    2: (0.0, -2.01288e-04, 4.19898e-06, 1.75627e-07, -2.12548e-09),
    9: (0.431402, -2.47963e-04, -8.89222e-06, 2.13615e-07, -9.80776e-09),
    14: (0.0, -7.68546e-04, -2.3554e-06, -4.09337e-07, 0.0),
    16: (0.0, 1.09701e-04, 1.20136e-05, -1.27262e-06, 0.0),
    18: (0.0, 2.3003e-04, 7.2881e-07, -2.881e-07, 0.0),
    19: (0.0, 7.77861e-04, -2.13214e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (32.169, 0.5, (1.85976, 40.6)),  # 1
        (8.8428, 2.4, None),
        (INF, 8.2, (1.90366, 31.3)),
        (INF, 1.659, None),
        (-8.8132, 0.4, (1.72916, 54.7)),  # 5
        (46.5279, 1.388, (1.84666, 23.8)),
        (-19.5211, d7, None),
        (INF, -0.2, None),  # 8: stop
        (7.4488, 3.6334, (1.51443, 63.3)),
        (-27.3694, 0.3578, None),  # 10
        (11.7426, 2.1168, (1.497, 81.6)),
        (-13.2145, 0.4, (1.8061, 33.3)),
        (11.1957, 0.4213, None),
        (12.6419, 1.7954, (1.51443, 63.3)),
        (-15.8039, d15, None),  # 15
        (-22.3387, 1.0, (1.60602, 57.4)),
        (6.8807, d17, None),
        (11.221, 3.2726, (1.60602, 57.4)),
        (-17.0894, 3.0, None),
        (INF, 0.9, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8279531B2/table-11")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

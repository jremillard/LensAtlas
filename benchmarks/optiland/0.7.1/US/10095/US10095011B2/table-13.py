"""US10095011B2/table-13: zoom lens, 16 elements, 16.46 to 48.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d29
    1: (16.46, 2.9, 42.1, 2.755, 19.429, 5.4, 37.999194),
    2: (28.0, 2.9, 26.7, 17.77, 8.582, 2.702, 50.968839),
    3: (48.5, 2.9, 16.1, 36.673, 2.029, 1.3, 66.433411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.586e-05, -3.377e-08, 6.561e-11, -3.584e-14),
    20: (0.0, -8.292e-06, -2.695e-08, -1.339e-11, 0.0),
    28: (0.0, -2.017e-05, -3.002e-08, 1.093e-10, 0.0),
    29: (0.0, -5.698e-07, -1.094e-08, 1.275e-10, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (172.901, 1.8, (1.84666, 23.8)),  # 1
        (85.927, 8.527, (1.72916, 54.7)),
        (332.762, 0.2, None),
        (75.122, 6.053, (1.7725, 49.6)),
        (170.367, d5, None),  # 5
        (68.489, 0.1, (1.52972, 42.7)),
        (49.432, 1.3, (1.883, 40.8)),
        (14.687, 9.806, None),
        (-39.496, 1.1, (1.83481, 42.7)),
        (58.716, 0.33, None),  # 10
        (39.07, 4.17, (1.6727, 32.1)),
        (-38.582, 1.634, None),
        (-22.932, 1.2, (1.7725, 49.6)),
        (55.154, 3.419, (1.84666, 23.8)),
        (-58.736, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (52.861, 4.724, (1.497, 81.6)),
        (-60.398, 0.508, None),
        (33.485, 6.66, (1.59522, 67.7)),
        (-71.481, 3.921, None),  # 20
        (-23.03, 3.674, (1.883, 40.8)),
        (5345.252, d22, None),
        (52.622, 5.675, (1.497, 81.6)),
        (-33.503, 0.63, None),
        (-455.993, 1.2, (1.80518, 25.4)),  # 25
        (67.707, 5.581, (1.497, 81.6)),
        (-58.661, 0.3, None),
        (-242.539, 4.793, (1.51633, 64.1)),
        (-55.47, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-13")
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

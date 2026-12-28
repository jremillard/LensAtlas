"""US8736971B2/example-3: zoom lens, 18 elements, 24.7 to 67.88 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d15, d24, d33
    1: (24.7, 2.91, 41.22, 2.75, 13.76, 8.79, 38.08),
    2: (34.93, 2.91, 31.77, 11.72, 7.73, 4.8, 46.62),
    3: (67.88, 2.91, 17.68, 30.3, 0.23, 0.74, 63.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 7.24687e-06, -9.33789e-09, 2.38226e-11, -5.23831e-14, 8.03521e-17),
    22: (0.0, 5.45182e-06, 4.70739e-09, 2.0643e-13, 7.1617e-14, -2.30646e-17),
    29: (0.0, 2.73159e-05, -1.56554e-07, 4.00484e-10, -7.50876e-13, 7.0143e-16),
    30: (0.0, 4.4299e-05, -1.3391e-07, 3.22402e-10, -4.4014e-13, 2.46872e-16),
}  # fmt: skip


def rows(d5, d15, d24, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (203.844, 2.1, (1.84666, 23.9)),  # 1
        (72.022, 7.41, (1.7725, 49.6)),
        (330.893, 0.15, None),
        (56.152, 6.73, (1.7725, 49.6)),
        (146.214, d5, None),  # 5
        (108.833, 1.6, (1.883, 40.8)),
        (16.535, 7.96, None),
        (-46.335, 1.15, (1.59522, 67.7)),
        (21.502, 4.18, (1.883, 40.8)),
        (66.987, 1.43, None),  # 10
        (126.217, 3.1, (1.5927, 35.3)),
        (-49.936, 1.62, None),
        (-23.459, 1.15, (1.72916, 54.7)),
        (432.841, 2.76, (1.84666, 23.9)),
        (-57.478, d15, None),  # 15
        (INF, 1.9, None),
        (INF, 0.0, None),  # 17: stop
        (27.563, 1.45, (1.883, 40.8)),
        (21.272, 11.03, (1.497, 81.5)),
        (-66.483, 0.2, None),  # 20
        (43.019, 2.7, (1.58313, 59.4)),
        (63.198, 4.67, None),
        (-45.003, 1.4, (1.72047, 34.7)),
        (-151.84, d24, None),
        (31.049, 6.94, (1.43875, 94.9)),  # 25
        (-216.866, 0.2, None),
        (47.221, 5.86, (1.497, 81.5)),
        (-71.326, 1.9, None),
        (-208.068, 2.13, (1.85006, 40.2)),
        (86.193, 2.76, None),  # 30
        (-613.677, 1.4, (1.834, 37.2)),
        (57.864, 5.29, (1.51633, 64.1)),
        (-61.669, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736971B2/example-3")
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

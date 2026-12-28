"""US9915811B2/table-6: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 25.085, 4.92, 23.413, 65.854235),
    2: (35.0, 4.6, 38.8, 15.485, 10.001, 15.564, 73.703011),
    3: (43.87, 4.6, 32.3, 7.751, 17.329, 5.816, 83.451193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.447e-06, -3.26e-10, -1.948e-13, -1.958e-15),
    29: (0.0, -3.209e-06, 2.326e-10, 2.241e-13, 2.444e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (69.831, 3.12, (1.7859, 44.2)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.911, 8.05, None),
        (52.344, 1.65, (1.755, 52.3)),
        (29.769, 9.28, None),  # 5
        (-72.757, 2.0, (1.618, 63.4)),
        (45.461, 5.29, None),
        (52.269, 8.64, (1.56732, 42.8)),
        (-95.077, d9, None),
        (53.398, 3.4, (1.54814, 45.8)),  # 10
        (125.856, 2.34, None),
        (104.138, 1.5, (1.8, 29.9)),
        (28.684, 6.98, (1.58144, 40.7)),
        (-153.716, 6.34, None),
        (78.51, 3.67, (1.497, 81.6)),  # 15
        (-125.616, 1.61, None),
        (INF, d17, None),  # 17: stop
        (-111.884, 1.5, (1.83481, 42.7)),
        (32.327, 4.29, (1.68893, 31.1)),
        (-124.154, 1.08, None),  # 20
        (-1204.327, 1.5, (1.85026, 32.3)),
        (139.318, 0.37, None),
        (56.411, 1.77, (1.80518, 25.4)),
        (67.23, d24, None),
        (35.945, 6.2, (1.801, 35)),  # 25
        (-1000.0, 1.5, (1.834, 37.2)),
        (23.047, 11.48, (1.497, 81.6)),
        (-53.099, 0.75, None),
        (-3272.914, 0.2, (1.52972, 42.7)),
        (-3272.914, 1.5, (1.834, 37.2)),  # 30
        (37.277, 7.31, (1.48749, 70.2)),
        (-94.39, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-6")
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

"""US9915811B2/table-35: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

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
    1: (28.7, 4.6, 45.3, 24.943, 4.76, 23.709, 66.851679),
    2: (35.0, 4.6, 38.9, 15.416, 9.8, 15.706, 74.85367),
    3: (43.87, 4.6, 32.3, 7.739, 17.09, 5.82, 84.74031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.577e-06, -4.243e-10, 7.278e-13, -2.727e-15),
    29: (0.0, -3.493e-06, 1.287e-09, -4.405e-12, 4.233e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (67.355, 2.5, (1.816, 46.6)),  # 1
        (27.2, 0.28, (1.52972, 42.7)),
        (23.051, 8.47, None),
        (62.399, 1.65, (1.6779, 55.3)),
        (31.542, 9.36, None),  # 5
        (-84.472, 2.0, (1.618, 63.4)),
        (45.529, 5.19, None),
        (52.133, 9.02, (1.56732, 42.8)),
        (-114.25, d9, None),
        (60.175, 3.41, (1.72047, 34.7)),  # 10
        (117.772, 2.27, None),
        (93.013, 1.5, (1.8, 29.9)),
        (29.802, 6.54, (1.54814, 45.8)),
        (-171.675, 6.333, None),
        (70.653, 3.89, (1.48749, 70.2)),  # 15
        (-113.044, 1.55, None),
        (INF, d17, None),  # 17: stop
        (-135.18, 1.5, (1.834, 37.2)),
        (30.999, 4.43, (1.69895, 30.1)),
        (-111.532, 1.35, None),  # 20
        (-161.16, 1.5, (1.834, 37.2)),
        (105.416, 0.85, None),
        (81.455, 2.05, (1.80518, 25.4)),
        (225.817, d24, None),
        (34.9, 5.59, (1.6968, 55.5)),  # 25
        (-3000.0, 1.5, (1.755, 52.3)),
        (21.95, 11.98, (1.497, 81.6)),
        (-52.568, 0.75, None),
        (-4804.554, 0.2, (1.52972, 42.7)),
        (-4804.554, 1.5, (1.834, 37.2)),  # 30
        (36.559, 7.27, (1.48749, 70.2)),
        (-105.169, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-35")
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

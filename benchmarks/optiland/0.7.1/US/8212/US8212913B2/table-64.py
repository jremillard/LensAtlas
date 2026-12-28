"""US8212913B2/table-64: zoom lens, 12 elements, 4.749 to 85.443 mm, f/2.92 to 4.58. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d24
    1: (4.7492, 2.92218, 38.8061, 0.4, 27.7989, 4.6967, 6.2669, 0.883675),
    2: (26.3755, 3.78528, 7.5754, 20.5746, 6.0791, 4.7259, 13.9571, 0.823421),
    3: (85.4432, 4.58117, 2.3477, 30.2663, 2.0, 20.5759, 4.2825, 0.816643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.66004e-05, -1.45229e-07, -5.14788e-09, 3.03201e-11),
    7: (0.0, 5.51384e-05, -2.11529e-06, 2.02129e-07, -3.15395e-09),
    15: (0.0, -5.62097e-04, 8.70517e-06, -2.31793e-06, 7.04998e-08),
    18: (0.0, -1.98764e-06, 1.51815e-06, 1.20687e-08, -1.25213e-09),
    22: (0.0, 2.17766e-03, -1.2533e-04, 5.84247e-06, -1.08289e-07),
}  # fmt: skip


def rows(d5, d11, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (54.679, 1.15, (1.84666, 23.8)),  # 1
        (33.8583, 5.331, (1.497, 81.6)),
        (-520.7563, 0.14, None),
        (29.0692, 3.4, (1.72916, 54.7)),
        (69.9408, d5, None),  # 5
        (205.6764, 1.4, (1.8047, 41)),
        (7.6055, 4.02, None),
        (-29.0941, 0.8, (1.7725, 49.6)),
        (13.882, 0.8911, None),
        (14.6918, 2.1, (1.92286, 20.9)),  # 10
        (247.1848, d11, None),
        (INF, 1.2, None),  # 12: stop
        (6.8427, 2.0, (1.497, 81.6)),
        (161.7114, 2.6, None),
        (12.8698, 1.7, (1.74993, 45.4)),  # 15
        (-12.1779, 0.45, (1.8061, 33.3)),
        (9.0204, d17, None),
        (17.7045, 2.6, (1.60602, 57.4)),
        (-14.3378, 0.55, (1.68893, 31.2)),
        (-57.2116, d20, None),  # 20
        (-10.2777, 0.95, (1.53116, 56)),
        (-6.687, 0.6, None),
        (INF, 0.9, (1.51633, 64)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-64")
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

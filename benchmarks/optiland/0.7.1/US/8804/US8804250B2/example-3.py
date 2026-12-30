"""Zoom lens, 7 elements, 4.43 to 17.38 mm, f/1.63 to 4.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d18
    1: (2.71779, 20.0749, 4.2392, 0.539997),
    2: (2.82958, 7.9724, 9.5922, 0.539935),
    3: (3.6822, 1.9157, 20.1022, 0.539741),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.713, -2.7953e-05, 1.61101e-06, -7.55213e-08, 6.33322e-10),
    6: (0.0, -0.000114385, -1.39804e-06, 0.0, 0.0),
    7: (0.0, 8.78698e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-1644.8249, 1.05, 1.7905),  # 1
        (5.7173, 3.37, None),
        (12.2365, 1.7, 1.92286),
        (24.0014, d4, None),
        (INF, 0.4, None),  # 5
        (8.0008, 2.5, 1.72903),
        (-204.7614, 0.1, None),
        (9.0605, 2.7, 1.804),
        (-21.3855, 0.8, 2.001),
        (5.0294, 0.85, None),  # 10
        (18.1102, 1.75, 1.603),
        (-19.1023, d12, None),
        (25.6091, 1.55, 1.618),
        (-28.3134, 2.5403, None),
        (INF, 0.21, 1.5168),  # 15
        (INF, 0.29, None),
        (INF, 0.5, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8804250B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.705)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""Zoom lens, 10 elements, 18.003 to 55.989 mm, f/3.55 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16, d18, d20
    1: (5.07127, 0.723, 15.564, 5.68, 4.117, 12.0, 0.99803),
    2: (7.9385, 6.78, 5.395, 4.463, 5.334, 20.502, 0.992659),
    3: (12.3053, 24.395, 1.5, 7.797, 2.0, 27.392, 0.985569),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 2.19144e-05, 5.65984e-07, 4.44506e-09),
    11: (0.0, 0.000129414, 1.03284e-06, 4.14428e-09),
    15: (0.0, -0.000175687, -3.31203e-08, -1.28446e-08),
    16: (0.0, -0.000133265, 7.419e-08, -8.73663e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (56.021, 2.2, 1.84666),  # 1
        (35.177, 5.817, 1.7725),
        (322.567, d3, None),
        (37.447, 1.2, 1.90366),
        (13.054, 9.095, None),  # 5
        (-17.897, 0.8, 1.48749),
        (23.009, 2.412, 1.84666),
        (-5284.098, d8, None),
        (INF, 1.0, None),
        (14.1, 2.647, 1.58313),  # 10
        (166.87, 0.806, None),
        (66.419, 1.0, 1.72342),
        (11.739, 10.724, 1.497),
        (-13.942, d14, None),
        (-23.916, 2.217, 1.4971),  # 15
        (-17.177, d16, None),
        (-14.128, 1.0, 1.90366),
        (-33.139, d18, None),
        (INF, 3.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9164259B2/example-3")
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
lens = build(table, epd=epd, angle=38.265)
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

"""Zoom lens, 16 elements, 200 to 400 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20, d27
    1: (19.09747, 103.84734, 214.084477),
    2: (35.02232, 43.02611, 258.978311),
    3: (20.25555, 12.08045, 304.687151),
}


def rows(d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (556.6699, 5.6, 1.90265),  # 1
        (182.4891, 15.6, 1.49782),
        (-348.0021, 0.7, None),
        (196.9633, 13.3, 1.49782),
        (-497.0185, 28.90961, None),  # 5
        (133.7195, 5.6, 1.86994),
        (106.4819, 10.0, 1.593189),
        (363.0432, 4.0, None),
        (955.5803, 4.4, 1.622801),
        (48.1582, 10.0, 1.80384),  # 10
        (98.8898, 12.0, None),
        (-128.8526, 4.4, 1.620409),
        (230.4363, 8.9, 1.805182),
        (297.9689, d14, None),
        (INF, 7.1, None),  # 15
        (-345.2112, 4.4, 1.6172),
        (257.6341, 4.4, None),
        (-334.755, 13.3, 1.804109),
        (-51.0355, 3.6, 1.622801),
        (211.2261, d20, None),  # 20
        (734.9501, 18.0, 1.603001),
        (-54.0709, 4.0, 1.86994),
        (-221.1085, 2.0, None),
        (1112.1401, 13.0, 1.49782),
        (-93.2704, 0.5, None),  # 25
        (327.8607, 8.0, 1.58144),
        (-1555.3522, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687026A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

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
    1: (81.47946, 103.32555, 217.982968),
    2: (94.13782, 43.95339, 264.696635),
    3: (77.1101, 14.2673, 311.410273),
}


def rows(d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (408.1949, 5.6, 1.90265),  # 1
        (236.833, 15.6, 1.49782),
        (-563.6803, 0.7, None),
        (168.707, 13.3, 1.49782),
        (3960.9202, 11.61089, None),  # 5
        (169.6147, 5.6, 1.86994),
        (90.3303, 19.6, 1.593189),
        (944.2422, 23.35819, None),
        (503.9006, 4.4, 1.622801),
        (67.8574, 7.0, 1.80384),  # 10
        (83.0626, 12.0, None),
        (-98.1129, 4.4, 1.620409),
        (191.7389, 8.9, 1.805182),
        (-495.679, d14, None),
        (INF, 7.1, None),  # 15
        (-151.0614, 4.4, 1.6172),
        (-1131.6318, 4.4, None),
        (-332.5643, 13.3, 1.804109),
        (-55.7196, 3.6, 1.622801),
        (191.9939, d20, None),  # 20
        (2393.0752, 18.0, 1.603001),
        (-53.7517, 4.0, 1.86994),
        (-196.5058, 2.0, None),
        (732.9417, 13.0, 1.49782),
        (-97.2486, 0.5, None),  # 25
        (404.2985, 8.0, 1.58144),
        (-768.936, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687026A/embodiment-4")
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

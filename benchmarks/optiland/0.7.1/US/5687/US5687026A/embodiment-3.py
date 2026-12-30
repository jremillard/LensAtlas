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
    1: (60.34261, 102.59773, 215.358339),
    2: (75.56044, 43.01099, 259.727153),
    3: (59.81087, 11.60168, 306.885914),
}


def rows(d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (380.0709, 5.6, 1.90265),  # 1
        (193.1121, 15.6, 1.49782),
        (-449.8209, 0.7, None),
        (178.7961, 13.3, 1.49782),
        (-6306.5778, 14.80274, None),  # 5
        (158.2089, 5.6, 1.86994),
        (84.8455, 19.6, 1.593189),
        (725.9812, 14.39242, None),
        (1019.0275, 4.4, 1.622801),
        (64.8412, 7.0, 1.80384),  # 10
        (93.7253, 12.0, None),
        (-120.883, 4.4, 1.620409),
        (162.9164, 8.9, 1.805182),
        (-1040.3725, d14, None),
        (INF, 7.1, None),  # 15
        (-151.2685, 4.4, 1.6172),
        (-25594.985, 4.4, None),
        (-310.2962, 13.3, 1.804109),
        (-55.9137, 3.6, 1.622801),
        (209.5549, d20, None),  # 20
        (4012.2432, 18.0, 1.603001),
        (-53.6192, 4.0, 1.86994),
        (-179.779, 2.0, None),
        (768.2466, 13.0, 1.49782),
        (-96.9107, 0.5, None),  # 25
        (316.4992, 8.0, 1.58144),
        (-10563.8229, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687026A/embodiment-3")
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

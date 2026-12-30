"""Camera lens, 9 elements, 100.48 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11
    1: (INF, 0.806),
    2: (146.28, 40.806),
}


def rows(d11):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (62.504, 4.021, 1.804),  # 1
        (-9446.37, 0.15, None),
        (34.697, 3.307, 1.83481),
        (61.586, 4.849, None),
        (166.095, 1.5, 1.76182),  # 5
        (28.381, 9.331, None),
        (-27.285, 1.8, 1.74077),
        (-161.506, 4.939, 1.834),
        (-35.702, 0.15, None),
        (206.844, 3.7, 1.804),  # 10
        (-75.061, d11, None),
        (-392.189, 3.0, 1.84666),
        (-80.499, 3.717, None),
        (-79.786, 1.5, 1.883),
        (44.076, 13.382, None),  # 15
        (61.272, 4.799, 1.713),
        (-576.557, 53.772429, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770516A/example-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

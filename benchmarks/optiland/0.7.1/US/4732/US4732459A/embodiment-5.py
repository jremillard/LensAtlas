"""Camera lens, 11 elements, 400 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d13, d22
    1: (INF, 86.847, 18.449, 111.614113),
    2: (3653.7418, 100.347, 4.949, 111.258299),
}


def rows(d8, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (366.543, 15.0, 1.49782),  # 1
        (-644.512, 0.0, None),
        (213.552, 21.0, 1.49782),
        (-441.81, 5.0, None),
        (-394.853, 4.8, 1.7495),  # 5
        (432.18, 1.3, None),
        (156.381, 14.0, 1.49782),
        (1095.641, d8, None),
        (-46400.0, 7.0, 1.7847),
        (-139.436, 2.5, 1.6516),  # 10
        (128.33, 10.0, None),
        (-172.383, 3.5, 1.5168),
        (104.035, d13, None),
        (487.163, 1.5, 1.67163),
        (98.542, 10.0, 1.59319),  # 15
        (-100.861, 25.5, None),
        (INF, 2.0, 1.5168),
        (INF, 7.7, None),
        (-161.289, 2.8, 1.78797),
        (-458.625, 1.0, None),  # 20
        (609.162, 5.7, 1.53172),
        (-191.968, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4732459A/embodiment-5")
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
out["m_2"] = magnification(lens)
print(json.dumps(out))

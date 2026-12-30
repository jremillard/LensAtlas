"""Telephoto lens with internal focusing, 12 elements, 300 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d17, d23
    1: (INF, 52.2724, 36.8207, 5.22, 96.49354),
    2: (1685.0494, 69.4098, 3.1843, 21.721, 96.49236),
}


def rows(d8, d13, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (248.8583, 6.2258, 1.7495),  # 1
        (149.7739, 2.182, None),
        (133.6304, 18.5, 1.497),
        (-317.0995, 0.5859, None),
        (130.9539, 14.496, 1.497),  # 5
        (938.4581, 7.4719, None),
        (-399.8887, 6.0, 1.834),
        (-5911.8564, d8, None),
        (-1176.4309, 9.5252, 1.84666),
        (-139.4432, 3.588, 1.6393),  # 10
        (-8552.4362, 1.2541, None),
        (-1073.3817, 3.4426, 1.6968),
        (93.0994, d13, None),
        (86.4715, 3.5687, 1.801),
        (57.056, 1.6186, None),  # 15
        (58.0496, 12.1657, 1.497),
        (-190.395, d17, None),
        (INF, 12.0, None),
        (-719.5271, 4.568, 1.56732),
        (52.1479, 10.0933, 1.8061),  # 20
        (529.2439, 0.5526, None),
        (68.1373, 6.3521, 1.6968),
        (42.0858, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927926B2/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

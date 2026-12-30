"""Camera lens, 7 elements, 392 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11
    1: (INF, 100.894, 25.11067),
    2: (3638.4372, 122.49994, 3.50473),
}


def rows(d6, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (146.3844, 4.0, 1.79631),  # 1
        (117.9741, 8.0, 1.49782),
        (4017.8299, 55.0, None),
        (82.2963, 2.9, 1.79631),
        (55.4783, 8.0, 1.518601),  # 5
        (131.2989, d6, None),
        (INF, 3.0, None),
        (-76.3192, 3.3, 1.860741),
        (-65.6282, 9.9, None),
        (-80.1658, 2.4, 1.5168),  # 10
        (76.8116, d11, None),
        (129.3711, 4.0, 1.49782),
        (-129.4865, 129.324384, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757555A/embodiment-5")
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
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

"""US7317581B2/table-7: zoom lens, 10 elements, 10.61 to 18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d18; F/4 is assumed, no result depends on it
    1: (10.61, 4.0, 19.97, 37.087523),
    2: (14.0, 4.0, 12.78, 43.921917),
    3: (18.0, 4.0, 7.78, 51.980877),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (89.173, 1.5, (1.7725, 49.6)),  # 1: stop
        (21.887, 9.86, None),
        (29.523, 1.5, (1.7725, 49.6)),
        (13.364, 6.19, None),
        (-100.706, 1.5, (1.804, 46.6)),  # 5
        (24.928, 0.65, None),
        (20.485, 7.71, (1.69895, 30.1)),
        (-15.0, 2.58, (1.804, 46.6)),
        (-236.216, d9, None),
        (56.329, 2.45, (1.64769, 33.8)),  # 10
        (-61.564, 0.1, None),
        (21.705, 4.48, (1.48749, 70.2)),
        (-16.595, 6.54, (1.834, 37.2)),
        (-45.175, 0.96, None),
        (4867.248, 1.5, (1.80518, 25.4)),  # 15
        (21.874, 1.65, None),
        (61.229, 2.77, (1.6516, 58.5)),
        (-23.031, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7317581B2/table-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

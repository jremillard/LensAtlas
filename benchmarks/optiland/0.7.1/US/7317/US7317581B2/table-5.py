"""US7317581B2/table-5: zoom lens, 10 elements, 10.54 to 18 mm. Optiland 0.7.1.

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
    1: (10.54, 4.0, 18.03, 37.007617),
    2: (14.0, 4.0, 10.86, 44.188717),
    3: (18.0, 4.0, 5.99, 52.516821),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (84.146, 1.5, (1.7725, 49.6)),  # 1: stop
        (21.107, 10.53, None),
        (33.45, 1.5, (1.7725, 49.6)),
        (14.368, 6.39, None),
        (-99.851, 1.5, (1.804, 46.6)),  # 5
        (22.858, 0.74, None),
        (20.744, 8.67, (1.69895, 30.1)),
        (-15.0, 1.2, (1.804, 46.6)),
        (-149.965, d9, None),
        (62.461, 2.45, (1.64769, 33.8)),  # 10
        (-62.461, 1.4, None),
        (22.449, 4.48, (1.497, 81.6)),
        (-16.162, 6.54, (1.834, 37.2)),
        (-42.045, 1.17, None),
        (284.711, 1.45, (1.80518, 25.4)),  # 15
        (21.819, 1.68, None),
        (60.349, 2.77, (1.6516, 58.5)),
        (-24.133, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7317581B2/table-5")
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

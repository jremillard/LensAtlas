"""US7317581B2/table-10: zoom lens, 10 elements, 9.98 to 16.1 mm. Optiland 0.7.1.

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
    1: (9.98, 4.0, 16.27, 38.772591),
    2: (12.0, 4.0, 10.74, 43.270827),
    3: (16.1, 4.0, 3.79, 52.388928),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (83.396, 1.9, (1.72916, 54.7)),  # 1: stop
        (21.0, 12.12, None),
        (102.623, 1.5, (1.7725, 49.6)),
        (17.729, 9.8, None),
        (-832.968, 1.5, (1.883, 40.8)),  # 5
        (22.738, 0.75, None),
        (21.045, 10.0, (1.71736, 29.5)),
        (-16.717, 1.5, (1.883, 40.8)),
        (-96.283, d9, None),
        (40.58, 6.88, (1.66998, 39.3)),  # 10
        (-921.183, 3.0, None),
        (23.503, 6.12, (1.497, 81.6)),
        (-14.577, 2.8, (1.883, 40.8)),
        (-43.338, 1.0, None),
        (264.137, 1.5, (1.80518, 25.4)),  # 15
        (25.756, 0.75, None),
        (77.383, 2.71, (1.6968, 55.5)),
        (-22.827, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7317581B2/table-10")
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

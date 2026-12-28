"""US5347399A/example-7: zoom lens, 12 elements, 103.01 to 290 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d6, d11, d22
    1: (103.01, 4.6, 2.3, 42.45, 47),
    2: (180, 4.9, 18.09, 22.11, 51.56),
    3: (290, 5.7, 24.1, 1.5, 66.15),
}


def rows(d6, d11, d22):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (102.942, 5.75, (1.56907, 71.3)),  # 1
        (-2238.318, 0.2, None),
        (95.49, 10.31, (1.43875, 95)),
        (-102.72, 0.98, None),
        (-102.802, 2.4, (1.84666, 23.9)),  # 5
        (-207.668, d6, None),
        (453, 5.1, (1.80518, 25.4)),
        (-44.85, 1.5, (1.6968, 55.5)),
        (51.555, 4.5, None),
        (-48.28, 1.5, (1.7725, 49.6)),  # 10
        (237.774, d11, None),
        (97.945, 3.9, (1.6485, 53)),
        (-112.953, 0.2, None),
        (39.443, 7.33, (1.497, 81.6)),
        (-90.719, 0.09, None),  # 15
        (-91.054, 1.5, (1.84666, 23.9)),
        (374.714, 14.7, None),
        (INF, 34.33, None),  # 18: stop
        (47.73, 3.17, (1.51742, 52.4)),
        (-2275, 1.8, None),  # 20
        (-34.106, 1.5, (1.8061, 40.9)),
        (34.106, 4.74, (1.78472, 25.7)),
        (-211.464, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5347399A/example-7")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

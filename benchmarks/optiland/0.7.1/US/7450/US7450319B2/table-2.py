"""US7450319B2/table-2: zoom lens, 12 elements, 40.8 to 146.7 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d3, d10, d22
    1: (40.8, 4.1, 2.34, 17.36, 28.68),
    2: (77.5, 4.8, 35.87, 10.5, 34.69),
    3: (146.7, 5.8, 46.81, 2.1, 55.22),
}


def rows(d3, d10, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (86.036, 5.28, (1.6031, 60.6)),  # 1
        (-102.465, 2.1, (1.8467, 23.8)),
        (-248.79, d3, None),
        (22.968, 1.09, (1.8467, 23.8)),
        (16.162, 5.69, None),  # 5
        (-53.64, 1.25, (1.4875, 70.2)),
        (17.706, 2.55, (1.8467, 23.8)),
        (71.411, 1.4, None),
        (-29.601, 1.1, (1.7725, 49.6)),
        (-1996.707, d10, None),  # 10
        (INF, 1.2, None),  # 11: stop
        (56.884, 3.4, (1.497, 81.5)),
        (-37.25, 0.15, None),
        (27.088, 4.81, (1.4875, 70.2)),
        (-22.581, 1.17, (1.9037, 31.3)),  # 15
        (-128.399, 12.75, None),
        (-44.665, 2.09, (1.5182, 58.9)),
        (-23.113, 0.2, None),
        (485.119, 1.79, (1.7618, 26.5)),
        (-55.909, 8.44, None),  # 20
        (-17.929, 0.88, (1.9037, 31.3)),
        (-42.416, d22, None),
        (INF, 4.63, (1.5163, 64.1)),
        (INF, 2.38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7450319B2/table-2")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

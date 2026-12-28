"""US7489452B2/table-1: zoom lens, 15 elements, 61.5 to 242.22 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d13, d20, d29
    1: (61.5, 4.1, 7.79, 33.69, 10.62, 67.505393),
    2: (129.98, 4.1, 51.82, 18.65, 4.5, 80.681672),
    3: (242.22, 4.1, 76.3, 2.92, 2.69, 89.218695),
}


def rows(d6, d13, d20, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (107.65, 2.6, (1.84666, 23.8)),  # 1
        (80.388, 1.95, None),
        (83.914, 8.8, (1.497, 81.6)),
        (-435.054, 0.3, None),
        (106.3, 4.7, (1.48749, 70.2)),  # 5
        (180.812, d6, None),
        (-288.152, 1.8, (1.7725, 49.6)),
        (34.871, 5.4, None),
        (-49.4, 1.8, (1.804, 46.6)),
        (67.227, 4.6, (1.84666, 23.8)),  # 10
        (-142.289, 0.5, None),
        (63.0, 3.4, (1.80518, 25.4)),
        (97.81, d13, None),
        (INF, 1.0, None),  # 14: stop
        (82.5, 5.6, (1.43875, 95)),  # 15
        (-105.19, 0.2, None),
        (75.438, 4.4, (1.72916, 54.7)),
        (-1693.408, 2.2, None),
        (-70.01, 2.1, (1.84666, 23.8)),
        (-360.0, d20, None),  # 20
        (35.636, 7.3, (1.618, 63.4)),
        (-564.33, 6.17, None),
        (483.314, 3.2, (1.7432, 49.3)),
        (31.92, 3.7, None),
        (666.343, 4.2, (1.60311, 60.7)),  # 25
        (-55.409, 0.3, None),
        (41.0, 11.0, (1.53172, 48.9)),
        (-24.213, 1.6, (1.7725, 49.6)),
        (103.398, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489452B2/table-1")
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

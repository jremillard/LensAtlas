"""US7489452B2/table-3: zoom lens, 16 elements, 61.5 to 242.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d14, d20, d29; F/4 is assumed, no result depends on it
    1: (61.5, 4.0, 12.05, 31.49, 10.15, 66.40706),
    2: (130.01, 4.0, 49.67, 17.78, 4.4, 81.570795),
    3: (242.83, 4.0, 71.8, 4.08, 2.5, 91.462989),
}


def rows(d6, d14, d20, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (106.017, 2.5, (1.84666, 23.8)),  # 1: stop
        (78.13, 1.15, None),
        (80.606, 8.67, (1.497, 81.6)),
        (-428.92, 1.83, None),
        (103.09, 4.0, (1.48749, 70.2)),  # 5
        (199.34, d6, None),
        (-206.316, 1.8, (1.7725, 49.6)),
        (33.981, 5.45, None),
        (-52.755, 1.7, (1.816, 46.6)),
        (55.651, 4.1, (1.84666, 23.8)),  # 10
        (-207.572, 0.73, None),
        (60.811, 4.0, (1.74, 28.3)),
        (250.0, 1.8, (1.816, 46.6)),
        (106.956, d14, None),
        (100.799, 5.0, (1.43875, 95)),  # 15
        (-161.034, 0.1, None),
        (70.953, 4.1, (1.72916, 54.7)),
        (-174.961, 1.9, None),
        (-62.65, 2.1, (1.84666, 23.8)),
        (-376.756, d20, None),  # 20
        (35.816, 7.34, (1.618, 63.4)),
        (-303.628, 4.28, None),
        (238.542, 5.37, (1.7432, 49.3)),
        (31.339, 4.06, None),
        (335.096, 3.44, (1.60311, 60.7)),  # 25
        (-63.603, 0.3, None),
        (42.818, 11.1, (1.54814, 45.8)),
        (-22.593, 1.5, (1.804, 46.6)),
        (113.475, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489452B2/table-3")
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

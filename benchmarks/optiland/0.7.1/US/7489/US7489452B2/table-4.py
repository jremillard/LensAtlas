"""US7489452B2/table-4: zoom lens, 16 elements, 56.06 to 242.95 mm. Optiland 0.7.1.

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
    1: (56.06, 4.0, 11.75, 34.5, 11.42, 63.206387),
    2: (129.59, 4.0, 49.39, 17.76, 4.09, 83.540063),
    3: (242.95, 4.0, 71.99, 4.07, 2.29, 92.791234),
}


def rows(d6, d14, d20, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (105.459, 2.5, (1.84666, 23.8)),  # 1: stop
        (77.795, 1.14, None),
        (80.096, 8.62, (1.497, 81.6)),
        (-473.184, 1.32, None),
        (104.323, 4.0, (1.48749, 70.2)),  # 5
        (213.696, d6, None),
        (-287.545, 1.8, (1.7725, 49.6)),
        (32.225, 6.04, None),
        (-52.06, 1.7, (1.816, 46.6)),
        (56.68, 4.23, (1.84666, 23.8)),  # 10
        (-205.225, 0.88, None),
        (59.79, 4.0, (1.74, 28.3)),
        (250.0, 1.8, (1.816, 46.6)),
        (106.312, d14, None),
        (105.461, 5.0, (1.43875, 95)),  # 15
        (-160.044, 0.86, None),
        (68.76, 4.1, (1.72916, 54.7)),
        (-224.336, 2.22, None),
        (-65.114, 2.1, (1.84666, 23.8)),
        (-517.391, d20, None),  # 20
        (36.087, 7.43, (1.618, 63.4)),
        (-326.27, 4.77, None),
        (273.959, 5.81, (1.7432, 49.3)),
        (31.902, 3.31, None),
        (314.303, 3.59, (1.60311, 60.7)),  # 25
        (-60.683, 0.3, None),
        (40.656, 11.1, (1.54814, 45.8)),
        (-22.712, 1.51, (1.804, 46.6)),
        (107.946, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489452B2/table-4")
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

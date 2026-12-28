"""US20110157719A1/embodiment-4: zoom lens, 17 elements, 51.909 to 193.211 mm, f/4.12 to 5.77.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d12, d20, d31
    1: (51.909, 4.12, 3.998, 21.801, 8.63, 17.656),
    2: (80.123, 4.7, 27.415, 15.717, 6.98, 25.39),
    3: (193.211, 5.77, 60.536, 1.5, 8.672, 37.916),
}


def rows(d5, d12, d20, d31):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (682.727, 1.3, (1.80518, 25.5)),  # 1
        (190.659, 3.9, (1.48749, 70.4)),
        (-178.208, 0.1, None),
        (67.542, 3.71, (1.497, 81.6)),
        (222.157, d5, None),  # 5
        (-195.946, 1.2, (1.83481, 42.7)),
        (25.905, 1.44, None),
        (27.146, 2.68, (1.84666, 23.8)),
        (67.921, 4.37, None),
        (-52.368, 1.2, (1.883, 40.8)),  # 10
        (57.368, 2.23, (1.84666, 23.8)),
        (-630.28, d12, None),
        (58.642, 2.83, (1.834, 37.3)),
        (-87.116, 0.1, None),
        (24.325, 3.27, (1.497, 81.6)),  # 15
        (116.244, 3.18, None),
        (23.587, 3.78, (1.48749, 70.4)),
        (-50.181, 1.0, (1.84666, 23.8)),
        (23.263, 2.74, None),
        (INF, d20, None),  # 20: stop
        (158.968, 3.67, (1.7495, 35)),
        (-12.33, 0.8, (1.834, 37.3)),
        (-38.046, 1.696, None),
        (-30.423, 1.6, (1.69895, 30.1)),
        (-18.589, 2.82, None),  # 25
        (-17.901, 0.8, (1.83481, 42.7)),
        (-92.802, 14.826, None),
        (-20.79, 1.2, (1.618, 63.4)),
        (-57.361, 0.1, None),
        (403.359, 2.53, (1.8061, 33.3)),  # 30
        (-53.208, d31, None),
        (INF, 2.8, (1.5168, 64.2)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20110157719A1/embodiment-4")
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

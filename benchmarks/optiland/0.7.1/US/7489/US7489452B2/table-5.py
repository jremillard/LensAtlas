"""US7489452B2/table-5: zoom lens, 14 elements, 61.5 to 242.49 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d17, d26; F/4 is assumed, no result depends on it
    1: (61.5, 4.0, 16.94, 32.43, 10.91, 65.971472),
    2: (130.0, 4.0, 49.53, 17.1, 4.94, 83.889551),
    3: (242.49, 4.0, 71.4, 3.0, 2.77, 93.396288),
}


def rows(d6, d11, d17, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (103.381, 1.8, (1.80518, 25.4)),  # 1: stop
        (75.878, 2.0, None),
        (87.014, 8.8, (1.497, 81.6)),
        (-239.344, 0.72, None),
        (65.866, 4.0, (1.48749, 70.2)),  # 5
        (84.802, d6, None),
        (-5332.62, 1.8, (1.7725, 49.6)),
        (36.109, 6.1, None),
        (-35.745, 1.8, (1.63854, 55.4)),
        (49.217, 4.1, (1.84666, 23.8)),  # 10
        (-234.004, d11, None),
        (63.635, 6.0, (1.43875, 95)),
        (-69.938, 0.3, None),
        (151.16, 2.6, (1.6968, 55.5)),
        (-545.783, 2.85, None),  # 15
        (-49.759, 1.7, (1.84666, 23.8)),
        (-122.508, d17, None),
        (40.243, 5.5, (1.62299, 58.2)),
        (2719.651, 10.8, None),
        (235.429, 1.6, (1.60562, 43.7)),  # 20
        (34.36, 3.08, None),
        (1245.201, 3.8, (1.51633, 64.1)),
        (-50.841, 0.3, None),
        (41.931, 11.0, (1.54814, 45.8)),
        (-27.071, 1.6, (1.804, 46.6)),  # 25
        (159.811, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489452B2/table-5")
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

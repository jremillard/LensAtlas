"""US6985304B2/table-1: zoom lens, 7 elements, 4.98 to 9.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d12, d14; F/4 is assumed, no result depends on it
    1: (4.98, 4.0, 18.4, 1.5, 5.022032),
    2: (7.04, 4.0, 8.48, 3.81, 5.016028),
    3: (9.96, 4.0, 1.5, 7.12, 4.981312),
}


def rows(d5, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (22.753, 1.2, (1.834, 37.34)),  # 1
        (8.014, 3.1, None),
        (-30.623, 1.0, (1.63854, 55.45)),
        (8.321, 4.2, (1.834, 37.34)),
        (-87.838, d5, None),  # 5
        (INF, 0.5, None),  # 6: stop
        (5.355, 2.6, (1.7433, 49.22)),
        (-26.306, 1.8, None),
        (-4.124, 1.0, (1.84666, 23.78)),
        (8.249, 0.6, None),  # 10
        (-165.952, 1.8, (1.7433, 49.22)),
        (-5.217, d12, None),
        (21.791, 2.3, (1.7859, 43.93)),
        (-20.078, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6985304B2/table-1")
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

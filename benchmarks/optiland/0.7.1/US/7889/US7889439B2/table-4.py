"""US7889439B2/table-4: zoom lens, 13 elements, 30 to 107.09 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d23, d29; F/4 is assumed, no result depends on it
    1: (30.0, 4.0, 2.8, 17.4541, 15.7213, 0.484692),
    2: (71.4999, 4.0, 21.7359, 7.0722, 22.5407, 0.482277),
    3: (107.09, 4.0, 26.5682, 1.5, 27.9069, 0.480365),
}


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (240.045, 0.95, (1.834, 37.16)),  # 1
        (57.2707, 3.0, (1.49782, 82.52)),
        (-78.081, 4.96, None),
        (45.8457, 3.39, (1.49782, 82.52)),
        (2463.4485, d5, None),  # 5
        (-51.4985, 1.78, (1.84666, 23.78)),
        (-17.8534, 0.8, (1.56384, 60.66)),
        (28.7811, 1.5, None),
        (-16.9251, 0.8, (1.62041, 60.29)),
        (-301.4407, d10, None),  # 10
        (INF, 0.5, None),  # 11: stop
        (-401.0383, 1.66, (1.497, 81.54)),
        (-35.3632, 0.1, None),
        (25.0498, 3.08, (1.603, 65.44)),
        (-15.7224, 0.8, (1.80384, 33.89)),  # 15
        (203.8341, 0.33, None),
        (17.4417, 2.36, (1.618, 63.33)),
        (-126.1678, 9.45, None),
        (-130.2123, 0.8, (1.83481, 42.71)),
        (8.3229, 3.1, (1.62004, 36.26)),  # 20
        (-21.328, 2.5, None),
        (-10.0516, 1.2, (1.788, 47.37)),
        (-17.1063, d23, None),
        (INF, 1.0, (1.5168, 64.12)),
        (INF, 1.5, None),  # 25
        (INF, 1.87, (1.5168, 64.12)),
        (INF, 0.4, None),
        (INF, 0.7, (1.5168, 64.12)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7889439B2/table-4")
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

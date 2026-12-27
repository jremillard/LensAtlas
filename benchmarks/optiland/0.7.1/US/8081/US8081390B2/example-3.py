"""US8081390B2/example-3: zoom lens, 17 elements, 82.4 to 388 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26, d29; F/4 is assumed, no result depends on it
    1: (82.4, 4.0, 3.2, 21.21, 3.98, 40.26, 28.3, 41.006255),
    2: (200.0, 4.0, 43.26, 11.6, 13.6, 29.88, 18.33, 61.3359),
    3: (388.0, 4.0, 61.37, 1.4, 23.79, 31.96, 3.92, 73.660635),
}


def rows(d5, d13, d19, d21, d26, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (186.6056, 3.6, (1.80518, 25.4)),  # 1
        (106.6724, 9.5, (1.49782, 82.6)),
        (-236.0925, 0.2, None),
        (79.8692, 7.7, (1.49782, 82.6)),
        (216.1842, d5, None),  # 5
        (1245.4086, 3.8, (1.80518, 25.4)),
        (-62.3722, 1.8, (1.8061, 40.9)),
        (44.6712, 4.0, None),
        (73.9833, 1.7, (1.64, 60.1)),
        (26.4127, 6.0, (1.80384, 33.9)),  # 10
        (95.27, 5.2, None),
        (-49.4813, 2.0, (1.795, 45.3)),
        (802.0738, d13, None),
        (70.7118, 5.5, (1.64, 60.1)),
        (-68.7799, 0.2, None),  # 15
        (48.6749, 5.2, (1.49782, 82.6)),
        (-122.491, 2.0, (1.7725, 49.6)),
        (77.7615, 2.5, None),
        (INF, d19, None),  # 19: stop
        (-31.8964, 2.5, (1.62041, 60.3)),  # 20
        (-41.3589, d21, None),
        (151.6384, 5.1, (1.48749, 70.5)),
        (-28.9806, 1.5, (1.80518, 25.4)),
        (-49.5568, 0.2, None),
        (57.3841, 2.9, (1.48749, 70.5)),  # 25
        (-762.4247, d26, None),
        (-119.3028, 1.4, (1.795, 45.3)),
        (23.0311, 4.0, (1.80518, 25.4)),
        (68.7798, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8081390B2/example-3")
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

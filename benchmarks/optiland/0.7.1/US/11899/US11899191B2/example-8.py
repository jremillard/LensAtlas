"""US11899191B2/example-8: zoom lens, 26 elements, 70 to 210 mm, f/2.5 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, d14, d22, d27, d33
    1: (70.0, 2.5, 0.99, 43.31, 19.85, 17.89),
    2: (170.0, 2.5, 54.52, 14.21, 1.5, 11.82),
    3: (210.0, 3.0, 61.9, 1.73, 7.44, 10.98),
}


def rows(d14, d22, d27, d33):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (345.108, 6.56, (1.6727, 32.1)),  # 1
        (-302.313, 1.15, None),
        (4168.195, 3.0, (1.883, 40.8)),
        (166.642, 33.02, None),
        (-113.636, 2.4, (1.883, 40.8)),  # 5
        (180.296, 5.87, (1.85478, 24.8)),
        (-592.171, 0.99, None),
        (10229.264, 6.87, (1.6779, 55.3)),
        (-122.47, 0.2, None),
        (351.085, 2.5, (1.84666, 23.8)),  # 10
        (81.821, 11.61, (1.59522, 67.7)),
        (-437.572, 0.19, None),
        (83.687, 7.66, (1.76385, 48.5)),
        (309.486, d14, None),
        (112.651, 5.24, (1.71736, 29.5)),  # 15
        (-137.792, 0.91, (1.437, 95.1)),
        (136.937, 2.29, None),
        (-1533.471, 0.81, (1.804, 46.5)),
        (32.466, 4.61, (1.80518, 25.5)),
        (67.289, 6.04, None),  # 20
        (-69.664, 1.0, (1.90043, 37.4)),
        (248.613, d22, None),
        (344.398, 3.71, (1.8485, 43.8)),
        (-131.448, 0.12, None),
        (-871.049, 3.75, (1.53775, 74.7)),  # 25
        (-102.32, 1.31, (1.84666, 23.8)),
        (-309.425, d27, None),
        (INF, 0.2, None),  # 28: stop
        (412.844, 3.01, (1.56883, 56)),
        (-307.157, 0.12, None),  # 30
        (48.293, 12.01, (1.53775, 74.7)),
        (-55.411, 0.8, (1.90043, 37.4)),
        (163.637, d33, None),
        (102.513, 1.2, (1.59282, 68.6)),
        (76.694, 7.4, (1.5927, 35.3)),  # 35
        (-77.76, 0.12, None),
        (43.099, 9.21, (1.53775, 74.7)),
        (-3725.697, 0.7, (1.8707, 40.7)),
        (35.95, 5.37, None),
        (97.786, 4.82, (1.5186, 69.9)),  # 40
        (-103.856, 13.69, None),
        (-32.791, 0.81, (1.55032, 75.5)),
        (145.479, 2.5, (1.84666, 23.8)),
        (-401.05, 43.21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11899191B2/example-8")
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

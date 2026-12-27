"""US10146031B2/example-5: zoom lens, 26 elements, 12.222 to 488.868 mm, f/3.62 to 4.52. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d8, d18, d26
    1: (12.222, 3.62, 2.725, 157.25, 1.742),
    2: (65.362, 3.62, 76.192, 70.554, 14.972),
    3: (488.868, 4.52, 108.506, 4.215, 48.997),
}


def rows(d8, d18, d26):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (131.5541, 7.583, (1.5168, 64.2)),  # 1
        (81.58994, 23.043, (1.497, 81.54)),
        (-560.44765, 0.23, None),
        (132.42843, 5.149, (1.72, 43.69)),
        (72.77751, 17.918, (1.497, 81.54)),  # 5
        (INF, 3.12, None),
        (-345.88848, 5.0, (1.7859, 44.2)),
        (-19122.52454, d8, None),
        (-758.26544, 1.0, (1.8061, 40.93)),
        (23.08854, 6.483, (1.78472, 25.68)),  # 10
        (92.85034, 2.328, None),
        (-171.73635, 1.2, (1.618, 63.33)),
        (149.0955, 2.117, None),
        (-270.34758, 3.291, (1.618, 63.33)),
        (90.23728, 4.153, None),  # 15
        (-47.72029, 3.692, (1.85026, 32.27)),
        (-23.99247, 1.21, (1.6968, 55.53)),
        (583.77935, d18, None),
        (78.82696, 3.63, (1.43875, 94.66)),
        (-81.32788, 0.1, None),  # 20
        (77.97033, 2.666, (1.91082, 35.25)),
        (37.71757, 4.398, (1.497, 81.54)),
        (-141.05498, 0.1, None),
        (60.94207, 4.051, (1.497, 81.54)),
        (-71.03006, 1.0, (1.713, 53.87)),  # 25
        (-194.54583, d26, None),
        (INF, 2.339, None),  # 27: stop
        (-60.9765, 1.011, (1.51823, 58.9)),
        (20.65321, 2.032, (1.90043, 37.37)),
        (37.2714, 3.191, None),  # 30
        (39.04588, 1.0, (1.497, 81.54)),
        (22.70986, 0.853, None),
        (33.0211, 3.0, (1.64769, 33.79)),
        (-58.14486, 1.0, None),
        (-69.23625, 4.309, (2.001, 29.13)),  # 35
        (52.04042, 36.968, None),
        (274.2993, 7.367, (1.69895, 30.13)),
        (-130.08944, 10.152, None),
        (51.50205, 2.737, (1.59522, 67.73)),
        (-118.68721, 3.282, None),  # 40
        (36.16043, 1.0, (1.804, 46.58)),
        (16.40924, 5.331, (1.497, 81.54)),
        (-39.25083, 0.199, None),
        (-43.64519, 1.0, (1.91082, 35.25)),
        (-173.30332, 20.0, None),  # 45
        (INF, 1.5, (1.5168, 64.2)),
        (INF, 5.33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10146031B2/example-5")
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
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
print(json.dumps(out))

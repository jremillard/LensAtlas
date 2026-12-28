"""US10732392B2/example-2: zoom lens, 29 elements, 14.49 to 1159.48 mm, f/3.61 to 10.85. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d9, d19, d28
    1: (14.49, 3.61, 1.01, 164.33, 3.0),
    2: (129.63, 3.83, 71.89, 70.66, 25.77),
    3: (1159.48, 10.85, 90.92, 0.89, 76.53),
}


def rows(d9, d19, d28):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (181.247, 3.08, (1.53996, 59.46)),  # 1
        (132.5132, 15.29, (1.497, 81.54)),
        (-808.2407, 0.26, None),
        (168.8248, 5.17, (1.83481, 42.74)),
        (93.5573, 13.86, (1.43875, 94.66)),  # 5
        (443.7902, 9.62, None),
        (92.5144, 18.69, (1.43875, 94.66)),
        (-315.3012, 2.47, (1.48749, 70.24)),
        (264.1823, d9, None),
        (205.076, 2.08, (1.72916, 54.09)),  # 10
        (57.9382, 13.42, None),
        (162.4751, 1.34, (1.744, 44.79)),
        (105.6408, 5.68, None),
        (788.3327, 1.49, (1.72916, 54.68)),
        (20.053, 4.82, (1.80518, 25.42)),  # 15
        (42.4563, 2.56, None),
        (-51.2088, 3.27, (1.80518, 25.42)),
        (-21.3806, 1.2, (1.804, 46.53)),
        (144.3332, d19, None),
        (77.6675, 4.44, (1.497, 81.54)),  # 20
        (-94.8086, 0.12, None),
        (81.188, 2.27, (1.95375, 32.32)),
        (39.4494, 5.42, (1.43875, 94.66)),
        (-167.9866, 0.12, None),
        (85.9703, 2.83, (1.43875, 94.66)),  # 25
        (992.4127, 0.56, None),
        (71.5275, 3.58, (1.51633, 64.14)),
        (128.2326, d28, None),
        (INF, 0.95, None),  # 29: stop
        (88.3719, 2.19, (1.83481, 42.74)),  # 30
        (21.4639, 6.07, (1.51742, 52.43)),
        (-32.4882, 1.2, (1.51633, 64.14)),
        (-1355.5219, 2.7, None),
        (-127.4034, 0.8, (1.51633, 64.14)),
        (52.0478, 0.12, None),  # 35
        (19.4913, 3.41, (1.6668, 33.05)),
        (973.8123, 0.61, None),
        (-81.1582, 0.8, (1.83481, 42.74)),
        (28.4078, 30.0, None),
        (32.9603, 2.91, (1.6398, 34.47)),  # 40
        (-49.6344, 0.12, None),
        (27.3244, 3.11, (1.497, 81.54)),
        (-37.7052, 0.8, (1.72916, 54.09)),
        (36.062, 1.0, None),
        (57.8032, 1.2, (1.816, 46.62)),  # 45
        (34.3027, 3.38, None),
        (INF, 1.0, (1.5168, 64.2)),
        (INF, 5.56, None),
        (101.6995, 1.2, (1.8919, 37.13)),
        (12.3482, 3.92, (1.497, 81.54)),  # 50
        (-25.3301, 5.0, None),
        (INF, 1.0, (1.51633, 64.05)),
        (INF, 22.38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10732392B2/example-2")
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
    # From surface 51, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[50:-1])
    )
print(json.dumps(out))

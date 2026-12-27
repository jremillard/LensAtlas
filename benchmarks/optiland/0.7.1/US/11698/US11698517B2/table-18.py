"""US11698517B2/table-18: zoom lens, 22 elements, 154.5 to 242.46 mm, f/5.3 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d6, d19, d29, d34, d39, d41, d43
    1: (154.5, 5.3, 33.864, 32.302, 30.133, 18.026, 18.328, 48.535, 0.982428),
    2: (250.0, 5.4, 99.903, 33.109, 21.957, 8.984, 27.37, 55.904, 0.981234),
    3: (582.0, 6.5, 142.276, 3.5, 24.487, 1.998, 34.356, 82.982, 0.964531),
    4: (132.05, 5.4, 33.864, 32.302, 30.133, 23.35, 13.004, 48.535, -13.564852),
    5: (185.45, 5.8, 99.903, 33.109, 21.957, 18.465, 17.889, 55.904, -28.151033),
    6: (242.46, 7.9, 142.276, 3.5, 24.487, 33.883, 2.471, 82.982, -77.012592),
}


def rows(d6, d19, d29, d34, d39, d41, d43):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (220.319, 3.0, (1.834, 37.3)),  # 1
        (127.262, 0.2, None),
        (126.5, 9.8, (1.497, 81.6)),
        (774.194, 0.15, None),
        (166.193, 9.3, (1.437, 95.1)),  # 5
        (-1868.579, d6, None),
        (291.576, 3.78, (1.74, 28.3)),
        (-494.359, 19.0, None),
        (-173.577, 1.0, (1.804, 46.5)),
        (60.827, 2.0, None),  # 10
        (55.256, 3.0, (1.86966, 20)),
        (98.474, 6.092, None),
        (95.553, 4.5, (1.6993, 51.1)),
        (-107.486, 1.808, None),
        (-167.295, 1.5, (1.8061, 40.9)),  # 15
        (70.631, 5.0, None),
        (-47.183, 1.5, (1.744, 44.8)),
        (94.272, 4.0, (1.65412, 39.7)),
        (-103.915, d19, None),
        (661.049, 3.873, (1.7725, 49.6)),  # 20
        (-66.823, 0.15, None),
        (64.592, 5.004, (1.497, 81.6)),
        (-52.657, 1.0, (1.91082, 35.2)),
        (101.219, 0.15, None),
        (37.47, 4.206, (1.673, 38.3)),  # 25
        (110.715, 2.455, None),
        (35.363, 1.0, (1.83481, 42.7)),
        (28.918, 5.761, None),
        (INF, d29, None),  # 29: stop
        (208.171, 4.15, (1.6134, 44.3)),  # 30
        (-34.586, 1.0, (2.001, 29.1)),
        (-63.459, 0.15, None),
        (106.953, 2.57, (1.90043, 37.4)),
        (392.438, d34, None),
        (90.49, 1.0, (1.90366, 31.3)),  # 35
        (34.131, 4.982, None),
        (-285.596, 1.0, (1.497, 81.6)),
        (35.81, 4.059, (1.7888, 28.4)),
        (410.899, d39, None),
        (-127.507, 1.5, (1.48749, 70.2)),  # 40
        (1090.662, d41, None),
        (INF, 1.5, (1.51633, 64.1)),
        (INF, d43, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11698517B2/table-18")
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
    # From surface 41, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[40:-1])
    )
print(json.dumps(out))

"""US7864445B2/embodiment-2: zoom lens, 23 elements, 72.14 to 193.97 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d6, d10, d17, d23, d43
    1: (72.14, 2.9, 16.7, 10.68, 1.58, 28.81, 18.32, 54.049709),
    2: (135.0, 2.9, 9.1, 26.38, 13.38, 14.37, 5.25, 54.060692),
    3: (193.97, 2.9, 6.35, 33.38, 17.34, 1.08, 7.59, 54.059644),
}


def rows(d6, d10, d17, d23, d43):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (314.575, 2.8, (1.7495, 35.3)),  # 1
        (117.542, 0.96, None),
        (141.139, 8.36, (1.497, 81.5)),
        (-300.657, 0.15, None),
        (75.124, 6.81, (1.497, 81.5)),  # 5
        (218.609, d6, None),
        (51.382, 2.3, (1.80518, 25.4)),
        (43.18, 1.43, None),
        (50.611, 8.6, (1.497, 81.5)),
        (33115.608, d10, None),  # 10
        (-1003.993, 1.4, (1.804, 46.6)),
        (34.333, 5.79, None),
        (-81.909, 1.4, (1.497, 81.5)),
        (36.914, 5.39, (1.84666, 23.9)),
        (341.176, 2.84, None),  # 15
        (-57.998, 1.4, (1.6968, 55.5)),
        (3742.48, d17, None),
        (169.934, 4.88, (1.6779, 55.3)),
        (-93.961, 0.15, None),
        (594.797, 6.28, (1.43387, 95.1)),  # 20
        (-45.332, 0.09, None),
        (-44.317, 1.6, (1.801, 35)),
        (-93.196, d23, None),
        (INF, 0.4, None),  # 24: stop
        (52.86, 3.55, (1.804, 46.6)),  # 25
        (160.464, 0.2, None),
        (51.23, 3.52, (1.7725, 49.6)),
        (82.622, 1.7, None),
        (4742.17, 1.6, (1.74, 28.3)),
        (37.278, 7.58, (1.497, 81.5)),  # 30
        (-114.057, 3.2, None),
        (205.849, 3.65, (1.80518, 25.4)),
        (-72.004, 1.4, (1.58313, 59.4)),
        (33.673, 4.87, None),
        (-69.3, 1.4, (1.744, 44.8)),  # 35
        (1788.356, 3.46, None),
        (181.747, 3.83, (1.804, 46.6)),
        (-82.196, 3.16, None),
        (265.558, 8.91, (1.48749, 70.2)),
        (-27.996, 2.0, (1.834, 37.2)),  # 40
        (-193.24, 5.0, None),
        (81.384, 3.31, (1.834, 37.2)),
        (307.388, d43, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7864445B2/embodiment-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

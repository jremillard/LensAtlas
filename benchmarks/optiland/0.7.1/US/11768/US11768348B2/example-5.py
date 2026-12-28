"""US11768348B2/example-5: zoom lens, 20 elements, 8 to 136 mm, f/1.9 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d15, d18, d26
    1: (8.0, 1.9, 34.51, 0.79, 48.69, 2.48, 44.73),
    2: (32.77, 1.9, 9.53, 39.16, 4.75, 9.15, 43.65),
    3: (136.0, 2.5, 2.32, 59.08, 3.58, 1.45, 32.6),
}


def rows(d8, d15, d18, d26):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (-410.90301, 2.2, (1.78, 35)),  # 1
        (72.33718, 1.32451, None),
        (74.21341, 23.73801, (1.43387, 95.1)),
        (-92.96069, 11.52441, None),
        (82.31845, 10.43059, (1.5924, 68.3)),  # 5
        (-314.06785, 0.15, None),
        (59.18678, 3.27925, (1.76385, 48.49)),
        (83.64088, d8, None),
        (75.64379, 0.9, (1.882997, 40.76)),
        (17.50614, 4.26893, None),  # 10
        (-36.57881, 5.80444, (1.808095, 22.76)),
        (-12.49063, 0.7, (1.882997, 40.76)),
        (56.26671, 0.2, None),
        (38.31295, 2.3728, (1.6668, 33.05)),
        (571.58114, d15, None),  # 15
        (-26.16746, 0.7, (1.756998, 47.82)),
        (41.34955, 2.39204, (1.84649, 23.9)),
        (1510.43396, d18, None),
        (INF, 2.3, None),  # 19: stop
        (-210.73026, 3.07797, (1.638539, 55.38)),  # 20
        (-34.65762, 0.15, None),
        (110.97692, 1.75519, (1.568832, 56.36)),
        (265.80108, 0.04585, None),
        (54.81863, 5.61394, (1.517417, 52.43)),
        (-29.04157, 0.9, (1.834807, 42.71)),  # 25
        (-69.19488, d26, None),
        (54.52663, 5.633, (1.496999, 81.54)),
        (-39.8774, 3.20273, None),
        (-38.79021, 1.4, (1.83403, 37.2)),
        (52.01068, 6.40229, (1.48749, 70.23)),  # 30
        (-39.99135, 0.14452, None),
        (71.80203, 6.63161, (1.50127, 56.5)),
        (-30.20975, 1.4, (1.834807, 42.71)),
        (-196.7374, 0.14948, None),
        (42.6021, 4.76513, (1.50127, 56.5)),  # 35
        (-125.90882, 4.0, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 7.47, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11768348B2/example-5")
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

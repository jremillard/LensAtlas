"""US10432870B2/table-18: zoom lens, 23 elements, 205.81 to 582.664 mm, f/6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d5, d10, d17, d21, d24
    1: (205.81, 6.489, 5.946, 56.735, 61.385, 17.502, 3.696, 18.354),
    2: (346.22, 6.489, 3.524, 90.089, 29.939, 15.594, 6.747, 15.303),
    3: (582.664, 6.489, 2.084, 113.674, 1.0, 20.948, 2.076, 19.974),
}


def rows(d5, d10, d17, d21, d24):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (238.587, 3.0, (1.80611, 40.73)),  # 1
        (105.6524, 11.138, (1.497, 81.61)),
        (1682.0251, 0.3, None),
        (114.8475, 11.323, (1.497, 81.61)),
        (-2049.3873, d5, None),  # 5
        (-263.2266, 2.0, (1.72916, 54.67)),
        (63.7471, 5.667, None),
        (-68.8307, 2.0, (1.48749, 70.44)),
        (86.5839, 4.112, (1.84666, 23.78)),
        (1487.4929, d10, None),  # 10
        (170.6233, 5.46, (1.497, 81.61)),
        (-88.8044, 0.3, None),
        (85.6951, 4.969, (1.497, 81.61)),
        (-292.456, 0.3, None),
        (55.9111, 6.76, (1.497, 81.61)),  # 15
        (-108.0955, 1.8, (1.91082, 35.25)),
        (149.0303, d17, None),
        (55.0261, 1.5, (1.84666, 23.78)),
        (28.7456, 5.277, (1.64769, 33.84)),
        (-522.7116, 1.853, None),  # 20
        (INF, d21, None),  # 21: stop
        (-797.7002, 2.917, (1.84666, 23.78)),
        (-58.1473, 1.0, (1.72916, 54.67)),
        (42.5636, d24, None),
        (-98.7167, 1.0, (1.92286, 20.88)),  # 25
        (26.9385, 3.866, (1.64769, 33.84)),
        (-27.6166, 1.071, None),
        (2273.8962, 3.055, (1.69895, 30.05)),
        (-25.5159, 1.0, (1.72916, 54.67)),
        (32.6011, 2.261, None),  # 30
        (53.4704, 4.4, (1.62004, 36.3)),
        (-18.2893, 1.0, (1.83481, 42.72)),
        (58.8733, 0.3, None),
        (28.5544, 3.02, (1.64769, 33.84)),
        (105.4962, 15.449, None),  # 35
        (33.3755, 6.219, (1.60342, 38.01)),
        (-42.3, 4.135, None),
        (-28.4743, 1.5, (1.95375, 32.32)),
        (215.3737, 39.727, None),
        (INF, 2.5, (1.5168, 64.2)),  # 40
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10432870B2/table-18")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

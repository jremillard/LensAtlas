"""US10310241B2/table-41: zoom lens, 14 elements, 51.4 to 194.569 mm, f/4.2 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d25
    1: (51.4, 4.2, 16.4, 4.123, 30.639, 41.255262),
    2: (99.844, 5.22, 8.2, 35.391, 15.174, 59.437551),
    3: (194.569, 5.78, 4.2, 74.884, 3.057, 69.546667),
}


def rows(d5, d10, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (71.592, 5.865, (1.603, 65.44)),  # 1
        (7024.156, 1.966, None),
        (312.454, 1.7, (1.788, 47.37)),
        (41.001, 7.378, (1.603, 65.44)),
        (425.713, d5, None),  # 5
        (-103.502, 1.2, (1.6779, 55.34)),
        (24.583, 4.2, (1.84666, 23.78)),
        (74.776, 2.806, None),
        (-90.36, 1.5, (1.834, 37.16)),
        (114.204, d10, None),  # 10
        (INF, 1.7, None),  # 11: stop
        (274.288, 4.056, (1.734, 51.47)),
        (-103.948, 0.1, None),
        (25.754, 6.106, (1.497, 81.55)),
        (-52.422, 1.2, (1.85026, 32.27)),  # 15
        (109.204, 15.0, None),
        (16.828, 3.6, (1.618, 63.33)),
        (25.738, 1.2, (1.58313, 59.37)),
        (17.186, 7.296, None),
        (33.718, 3.45, (1.6968, 55.53)),  # 20
        (-49.965, 4.207, None),
        (-18.238, 1.5, (1.883, 40.76)),
        (108.501, 0.2, None),
        (54.25, 2.633, (1.74, 28.3)),
        (-118.278, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-41")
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

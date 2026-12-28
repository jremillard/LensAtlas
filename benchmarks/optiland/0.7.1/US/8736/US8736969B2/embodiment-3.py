"""US8736969B2/embodiment-3: zoom lens, 22 elements, 11 to 396 mm, f/2.2 to 3.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d25
    1: (11.0, 2.2, 26.57, 0.49, 168.9, 16.53, 2.29),
    2: (396.0, 3.38, 0.8, 168.59, 7.41, 5.24, 6.97),
}


def rows(d10, d18, d21, d25):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-6470.438, 4.65, (1.83481, 42.7)),  # 1
        (263.789, 0.41, None),
        (257.191, 21.87, (1.43387, 95.1)),
        (-302.578, 19.0, None),
        (621.481, 7.9, (1.43387, 95.1)),  # 5
        (-1303.007, 0.31, None),
        (309.039, 8.29, (1.43387, 95.1)),
        (2256.312, 0.31, None),
        (123.648, 12.21, (1.43387, 95.1)),
        (354.946, d10, None),  # 10
        (73.35, 1.52, (1.883, 40.8)),
        (33.14, 10.5, None),
        (-62.561, 1.37, (1.816, 46.6)),
        (795.04, 0.12, None),
        (379.309, 6.48, (1.80809, 22.8)),  # 15
        (-44.844, 1.05, None),
        (-42.112, 1.67, (1.816, 46.6)),
        (-869.744, d18, None),
        (-50.6, 1.3, (1.717, 47.9)),
        (52.827, 4.68, (1.84649, 23.9)),  # 20
        (257.215, d21, None),
        (169.314, 6.97, (1.62041, 60.3)),
        (-65.411, 0.15, None),
        (165.633, 6.27, (1.51633, 64.1)),
        (-81.067, d25, None),  # 25
        (INF, 3.0, None),  # 26: stop
        (35.669, 4.73, (1.48749, 70.2)),
        (173.744, 1.3, (1.6398, 34.5)),
        (71.458, 2.98, None),
        (84.57, 5.43, (1.48749, 70.2)),  # 30
        (-40.308, 1.5, (1.883, 40.8)),
        (53.151, 48.0, None),
        (-103.809, 3.77, (1.497, 81.5)),
        (-33.997, 0.47, None),
        (68.848, 3.15, (1.51742, 52.4)),  # 35
        (257.071, 1.47, None),
        (23.946, 6.16, (1.51742, 52.4)),
        (-119.197, 1.2, (1.83481, 42.7)),
        (25.438, 2.02, None),
        (37.34, 3.52, (1.48749, 70.2)),  # 40
        (460.304, 3.8, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.72, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736969B2/embodiment-3")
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

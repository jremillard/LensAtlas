"""US8179609B2/embodiment-5: zoom lens, 22 elements, 7.8 to 171.17 mm, f/1.8 to 2.67. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d11, d18, d21, d29, d42
    1: (7.8, 1.8, 35.19, 0.68, 52.45, 5.96, 35.74, 8.033712),
    2: (10.34, 1.8, 28.0, 6.74, 34.45, 8.57, 45.07, 8.033005),
    3: (171.17, 2.67, 1.84, 51.77, 6.58, 1.44, 35.05, 8.010378),
}


def rows(d11, d18, d21, d29, d42):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (-755.347, 2.3, (1.72047, 34.7)),  # 1
        (145.373, 4.33, None),
        (369.343, 2.3, (1.7552, 27.5)),
        (118.563, 10.4, (1.43875, 95)),
        (-276.99, 0.4, None),  # 5
        (131.718, 8.84, (1.43387, 95.1)),
        (-255.375, 6.75, None),
        (155.085, 6.73, (1.5924, 68.3)),
        (-423.339, 0.15, None),
        (59.56, 7.03, (1.755, 52.3)),  # 10
        (142.467, d11, None),
        (119.523, 1.0, (1.883, 40.8)),
        (13.72, 5.35, None),
        (-50.166, 6.48, (1.84666, 23.8)),
        (-11.379, 0.75, (1.883, 40.8)),  # 15
        (82.736, 0.18, None),
        (26.449, 2.2, (1.6668, 33)),
        (66.763, d18, None),
        (-28.997, 0.75, (1.7432, 49.3)),
        (46.522, 2.88, (1.84649, 23.9)),  # 20
        (-5964.013, d21, None),
        (INF, 1.0, None),  # 22: stop
        (2830.368, 3.64, (1.65844, 50.9)),
        (-49.377, 0.15, None),
        (288.177, 3.9, (1.53172, 48.8)),  # 25
        (-60.383, 0.15, None),
        (88.897, 5.82, (1.48749, 70.2)),
        (-36.965, 1.0, (1.883, 40.8)),
        (-133.791, d29, None),
        (45.023, 5.93, (1.48749, 70.2)),  # 30
        (-81.516, 0.72, None),
        (687.959, 1.0, (1.883, 40.8)),
        (23.357, 7.68, (1.48749, 70.2)),
        (-94.76, 0.15, None),
        (65.588, 8.0, (1.48749, 70.2)),  # 35
        (-24.357, 1.0, (1.883, 40.8)),
        (-414.432, 2.32, None),
        (114.894, 6.03, (1.56732, 42.8)),
        (-33.513, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),  # 40
        (INF, 13.2, (1.51633, 64.1)),
        (INF, d42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-5")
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

"""US8179609B2/embodiment-12: zoom lens, 21 elements, 8 to 127.35 mm, f/1.9 to 2.05. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d10, d17, d20, d22, d41
    1: (8.0, 1.9, 34.51, 0.56, 54.09, 13.45, 13.95, 6.998652),
    2: (10.25, 1.89, 28.23, 6.73, 35.2, 16.34, 23.78, 6.986352),
    3: (127.35, 2.05, 2.47, 46.73, 7.88, 8.51, 18.93, 6.965237),
}


def rows(d10, d17, d20, d22, d41):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (-163.326, 2.3, (1.7552, 27.5)),  # 1
        (135.188, 8.1, None),
        (354.309, 11.41, (1.43875, 94.9)),
        (-133.684, 0.4, None),
        (253.11, 8.8, (1.43387, 95.1)),  # 5
        (-193.587, 10.02, None),
        (118.587, 10.94, (1.5924, 68.3)),
        (-228.593, 0.15, None),
        (54.147, 6.27, (1.755, 52.3)),
        (91.651, d10, None),  # 10
        (48.328, 1.0, (1.883, 40.8)),
        (14.954, 8.78, None),
        (-60.438, 7.62, (1.80809, 22.8)),
        (-13.587, 0.75, (1.883, 40.8)),
        (70.376, 0.18, None),  # 15
        (27.454, 2.37, (1.6668, 33)),
        (53.13, d17, None),
        (-48.773, 0.75, (1.7432, 49.3)),
        (41.859, 2.5, (1.84649, 23.9)),
        (150.75, d20, None),  # 20
        (101.812, 4.01, (1.7725, 49.6)),
        (-84.362, d22, None),
        (INF, 1.5, None),  # 23: stop
        (76.376, 3.97, (1.53172, 48.8)),
        (-184.227, 0.4, None),  # 25
        (137.843, 6.39, (1.48749, 70.2)),
        (-33.92, 1.0, (1.883, 40.8)),
        (-179.819, 36.0, None),
        (-776.735, 4.19, (1.48749, 70.2)),
        (-37.38, 4.83, None),  # 30
        (-88.291, 1.0, (1.83489, 42.6)),
        (20.098, 8.24, (1.48749, 70.2)),
        (-61.065, 0.15, None),
        (51.078, 6.5, (1.497, 81.5)),
        (-29.677, 1.0, (1.883, 40.8)),  # 35
        (-51610.863, 0.29, None),
        (43.139, 6.1, (1.57501, 41.5)),
        (-40.441, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),  # 40
        (INF, d41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-12")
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

"""US9739988B2/embodiment-6: zoom lens, 23 elements, 8 to 160 mm, f/1.9 to 2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d11, d18, d23, d27
    1: (8.0, 1.9, 34.51, 0.8, 57.77, 10.1, 0.96),
    2: (35.77, 1.89, 8.74, 38.42, 8.55, 13.92, 8.74),
    3: (160.0, 2.74, 1.97, 53.06, 9.41, 1.45, 5.7),
}


def rows(d11, d18, d23, d27):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-190.12, 2.3, (1.801, 35)),  # 1
        (462.695, 3.94, None),
        (-959.747, 2.3, (1.801, 35)),
        (91.054, 17.39, (1.497, 81.5)),
        (-127.266, 0.4, None),  # 5
        (184.326, 8.04, (1.43387, 95.1)),
        (-323.399, 6.9, None),
        (116.975, 11.0, (1.618, 63.3)),
        (-225.193, 0.15, None),
        (63.153, 5.48, (1.7725, 49.6)),  # 10
        (114.604, d11, None),
        (50.1, 0.9, (1.883, 40.8)),
        (14.895, 6.98, None),
        (-102.336, 8.24, (1.80809, 22.8)),
        (-14.817, 0.7, (1.883, 40.8)),  # 15
        (59.724, 0.2, None),
        (25.261, 2.94, (1.6668, 33)),
        (49.419, d18, None),
        (-391.926, 0.75, (1.7725, 49.6)),
        (33.745, 2.92, (1.69895, 30.1)),  # 20
        (-777.664, 2.75, None),
        (-26.308, 0.75, (1.7725, 49.6)),
        (-76.578, d23, None),
        (-91.16, 3.34, (1.63854, 55.4)),
        (-34.513, 0.15, None),  # 25
        (185.188, 1.6, (1.51633, 64.1)),
        (238.935, d27, None),
        (INF, 1.3, None),  # 28: stop
        (57.697, 7.49, (1.51742, 52.4)),
        (-28.726, 0.9, (1.83481, 42.7)),  # 30
        (-69.744, 32.4, None),
        (78.157, 5.46, (1.497, 81.5)),
        (-51.198, 14.07, None),
        (-50.184, 1.4, (1.83403, 37.2)),
        (27.375, 5.52, (1.48749, 70.2)),  # 35
        (-132.597, 0.14, None),
        (55.26, 7.35, (1.50127, 56.5)),
        (-21.926, 1.4, (1.83481, 42.7)),
        (-59.639, 0.15, None),
        (55.783, 5.38, (1.50127, 56.5)),  # 40
        (-44.931, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.48, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9739988B2/embodiment-6")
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
    # From surface 41, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[40:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

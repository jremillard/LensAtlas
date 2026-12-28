"""US8179609B2/embodiment-3: zoom lens, 21 elements, 8 to 165.22 mm, f/1.9 to 2.73. Optiland 0.7.1.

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
    1: (8.0, 1.9, 34.51, 0.09, 56.33, 5.34, 3.81, 8.243276),
    2: (10.51, 1.9, 27.62, 7.54, 38.02, 8.48, 11.53, 8.23474),
    3: (165.22, 2.73, 1.91, 51.77, 7.62, 1.26, 4.91, 8.2481),
}


def rows(d10, d17, d20, d22, d41):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (-194.969, 2.3, (1.7552, 27.5)),  # 1
        (151.569, 5.79, None),
        (526.478, 7.89, (1.43875, 95)),
        (-155.307, 0.4, None),
        (183.311, 8.31, (1.43387, 95.1)),  # 5
        (-217.52, 6.54, None),
        (121.218, 9.13, (1.5924, 68.3)),
        (-285.619, 0.15, None),
        (57.054, 5.51, (1.755, 52.3)),
        (103.207, d10, None),  # 10
        (61.128, 1.0, (1.883, 40.8)),
        (13.805, 6.23, None),
        (-46.148, 7.2, (1.80809, 22.8)),
        (-12.311, 0.75, (1.883, 40.8)),
        (91.239, 0.18, None),  # 15
        (28.434, 2.36, (1.6668, 33)),
        (69.828, d17, None),
        (-36.701, 0.75, (1.7432, 49.3)),
        (61.864, 2.5, (1.84649, 23.9)),
        (-13098.195, d20, None),  # 20
        (161.505, 4.17, (1.71999, 50.2)),
        (-41.459, d22, None),
        (INF, 1.5, None),  # 23: stop
        (68.204, 2.93, (1.53172, 48.8)),
        (6294.21, 0.15, None),  # 25
        (68.581, 6.18, (1.48749, 70.2)),
        (-32.653, 1.0, (1.883, 40.8)),
        (-2158.784, 36.0, None),
        (301.023, 4.32, (1.48749, 70.2)),
        (-39.066, 1.17, None),  # 30
        (-109.789, 1.0, (1.83489, 42.6)),
        (21.791, 6.98, (1.48749, 70.2)),
        (-94.905, 0.15, None),
        (61.773, 7.17, (1.497, 81.5)),
        (-25.764, 1.0, (1.883, 40.8)),  # 35
        (-121.376, 0.27, None),
        (57.366, 6.14, (1.57501, 41.5)),
        (-38.473, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),  # 40
        (INF, d41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-3")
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

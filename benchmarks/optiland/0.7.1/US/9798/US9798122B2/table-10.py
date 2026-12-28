"""US9798122B2/table-10: zoom lens, 19 elements, 71.97 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d8, d16, d21, d23, d36
    1: (71.97, 2.9, 17.2, 3.43, 27.11, 8.41, 32.52, 49.320493),
    2: (100.0, 2.9, 12.2, 21.42, 21.76, 11.02, 17.27, 49.316984),
    3: (194.0, 2.9, 6.2, 44.85, 4.0, 20.82, 1.8, 49.329553),
}


def rows(d8, d16, d21, d23, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (302.414, 2.3, (1.834, 37.2)),  # 1
        (84.846, 0.24, None),
        (87.27, 8.48, (1.497, 81.6)),
        (348.81, 0.3, None),
        (93.927, 11.61, (1.43875, 95)),  # 5
        (-304.078, 0.2, None),
        (89.362, 7.29, (1.59522, 67.7)),
        (335.379, d8, None),
        (-523.303, 5.09, (1.90366, 31.3)),
        (-58.773, 1.4, (1.816, 46.6)),  # 10
        (55.864, 4.76, None),
        (-142.387, 1.33, (1.59522, 67.7)),
        (47.858, 6.14, (1.80518, 25.5)),
        (-297.446, 2.48, None),
        (-62.923, 1.1, (1.83481, 42.7)),  # 15
        (288.954, d16, None),
        (192.402, 5.65, (1.804, 46.6)),
        (-67.359, 0.2, None),
        (-188.034, 5.29, (1.497, 81.6)),
        (-47.686, 1.35, (1.84666, 23.8)),  # 20
        (-93.255, d21, None),
        (-57.152, 1.5, (1.6134, 44.3)),
        (-103.11, d23, None),
        (INF, 1.2, None),  # 24: stop
        (35.792, 8.56, (1.59522, 67.7)),  # 25
        (-471.926, 0.46, None),
        (35.774, 5.02, (1.43875, 95)),
        (114.08, 1.68, None),
        (-365.946, 1.3, (1.7859, 44.2)),
        (34.807, 17.71, None),  # 30
        (85.718, 5.77, (1.59522, 67.7)),
        (-94.917, 11.15, None),
        (-29.005, 1.3, (1.816, 46.6)),
        (-98.542, 0.22, None),
        (-190.567, 3.35, (1.90366, 31.3)),  # 35
        (-63.651, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798122B2/table-10")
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

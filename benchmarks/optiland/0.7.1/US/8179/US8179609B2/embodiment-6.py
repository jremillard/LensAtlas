"""US8179609B2/embodiment-6: zoom lens, 23 elements, 10.5 to 389.75 mm, f/2 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d28, d45
    1: (10.5, 2.0, 27.65, 1.11, 128.18, 10.75, 14.29, 9.850169),
    2: (56.74, 2.0, 5.54, 87.62, 21.7, 27.82, 17.19, 9.858794),
    3: (389.75, 4.0, 0.81, 123.45, 9.43, 2.17, 19.28, 9.823318),
}


def rows(d10, d18, d21, d28, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-19301.78, 3.0, (1.8061, 40.9)),  # 1
        (202.516, 0.88, None),
        (194.296, 13.71, (1.43387, 95.1)),
        (-243.941, 10.21, None),
        (188.011, 7.81, (1.43387, 95.1)),  # 5
        (1582.239, 0.2, None),
        (157.477, 7.02, (1.43387, 95.1)),
        (466.036, 0.2, None),
        (117.921, 7.91, (1.43387, 95.1)),
        (304.547, d10, None),  # 10
        (1604.466, 1.0, (1.883, 40.8)),
        (21.661, 7.46, None),
        (-51.352, 0.9, (1.816, 46.6)),
        (307.087, 0.7, None),
        (42.981, 5.33, (1.80809, 22.8)),  # 15
        (-91.985, 0.45, None),
        (-256.169, 1.1, (1.816, 46.6)),
        (102.422, d18, None),
        (-62.236, 1.3, (1.717, 47.9)),
        (69.568, 2.69, (1.84649, 23.9)),  # 20
        (462.652, d21, None),
        (1889.513, 5.28, (1.60738, 56.8)),
        (-54.718, 0.15, None),
        (50.333, 7.92, (1.51823, 58.9)),
        (-107.561, 0.35, None),  # 25
        (37.75, 9.01, (1.48749, 70.2)),
        (-67.3, 1.5, (1.834, 37.2)),
        (48.501, d28, None),
        (INF, 1.0, None),  # 29: stop
        (704.545, 3.5, (1.48749, 70.2)),  # 30
        (-45.672, 1.5, (1.883, 40.8)),
        (151.874, 48.91, None),
        (-101.801, 5.47, (1.51742, 52.4)),
        (-38.679, 0.15, None),
        (537.796, 1.2, (1.7725, 49.6)),  # 35
        (129.74, 5.3, (1.51742, 52.4)),
        (-60.602, 0.4, None),
        (50.575, 7.42, (1.51742, 52.4)),
        (-40.018, 1.2, (1.883, 40.8)),
        (81.56, 0.15, None),  # 40
        (31.27, 5.9, (1.48749, 70.2)),
        (152.056, 3.8, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-6")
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

"""US8913328B2/table-4: zoom lens, 16 elements, 15.45 to 43.66 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d12, d18, d33
    1: (15.45, 2.9, 17.5, 1.19, 10.72, 6.89, 0.525839),
    2: (26.0, 2.9, 10.2, 10.63, 7.23, 0.94, 0.52415),
    3: (43.66, 2.9, 6.0, 15.9, 1.49, 1.4, 0.532575),
}


def rows(d7, d12, d18, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (-119.189, 1.1, (1.6398, 34.5)),  # 1
        (40.882, 4.59, (1.497, 81.6)),
        (-82.262, 0.1, None),
        (67.349, 2.9, (1.48749, 70.4)),
        (-204.758, 4.99, None),  # 5
        (25.128, 3.48, (1.497, 81.6)),
        (380.221, d7, None),
        (-99.86, 1.0, (1.83481, 42.7)),
        (6.217, 2.0, (1.84666, 23.8)),
        (20.055, 0.91, None),  # 10
        (-19.872, 0.8, (1.72916, 54.7)),
        (112.744, d12, None),
        (-54.483, 1.39, (1.72916, 54.7)),
        (-25.286, 0.1, None),
        (27.72, 2.26, (1.48749, 70.4)),  # 15
        (-14.911, 0.8, (1.84666, 23.8)),
        (-29.157, 0.24, None),
        (INF, d18, None),  # 18: stop
        (14.325, 1.41, (1.497, 81.6)),
        (77.357, 0.1, None),  # 20
        (6.966, 2.36, (1.618, 63.4)),
        (42.189, 0.9, (1.54814, 45.8)),
        (4.992, 4.27, None),
        (31.994, 1.67, (1.7495, 35)),
        (-18.686, 0.59, None),  # 25
        (-9.728, 0.8, (1.72342, 38)),
        (14.85, 0.2, None),
        (10.986, 2.27, (1.48749, 70.4)),
        (-21.759, 6.37, None),
        (INF, 0.55, (1.51633, 64.1)),  # 30
        (INF, 2.02, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8913328B2/table-4")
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

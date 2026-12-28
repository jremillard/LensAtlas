"""US9696530B2/table-13: zoom lens, 15 elements, 15.3 to 44 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d18, d29
    1: (15.3, 2.9, 18.6, 1.4, 14.466, 3.897, 1.138629),
    2: (28.0, 2.9, 9.9, 8.705, 8.257, 2.801, 1.138393),
    3: (44.0, 2.9, 6.2, 11.403, 1.01, 7.35, 1.137547),
}


def rows(d7, d14, d18, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (47.571, 1.0, (1.81392, 44.7)),  # 1
        (18.851, 2.885, (1.497, 81.6)),
        (36.211, 0.2, None),
        (24.973, 3.551, (1.497, 81.6)),
        (-328.838, 4.0, None),  # 5
        (21.818, 3.386, (1.497, 81.6)),
        (-373.11, d7, None),
        (-46.44, 0.8, (1.79196, 44.2)),
        (11.456, 1.712, None),
        (-25.268, 0.8, (1.48749, 70.2)),  # 10
        (12.217, 1.561, (1.84666, 23.8)),
        (73.003, 0.582, None),
        (-75.747, 0.75, (1.72916, 54.7)),
        (-116.222, d14, None),
        (INF, 1.0, None),  # 15: stop
        (35.766, 2.511, (1.65001, 51.7)),
        (-10.279, 0.75, (1.80518, 25.4)),
        (-23.665, d18, None),
        (29.716, 1.216, (1.7725, 49.6)),
        (84.709, 0.25, None),  # 20
        (7.939, 2.85, (1.497, 81.6)),
        (1153.092, 0.75, (1.65844, 50.9)),
        (9.397, 5.956, None),
        (29.57, 1.85, (1.60562, 43.7)),
        (-11.779, 1.091, None),  # 25
        (-7.581, 0.8, (1.801, 35)),
        (-30.795, 8.2, None),
        (INF, 1.05, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9696530B2/table-13")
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

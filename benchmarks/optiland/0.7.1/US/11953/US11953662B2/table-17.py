"""US11953662B2/table-17: zoom lens, 22 elements, 103 to 173.5 mm, f/4.5 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d17, d22, d23, d26, d33, d41, d43
    1: (103.0, 4.5, 12.0, INF, 3.188, 31.431, 1.61, 6.101, 21.565, 13.974, 60.642, 0.999287),
    2: (200.0, 5.1, 6.1, INF, 63.44, 19.872, 7.9, 18.116, 14.818, 9.941, 64.676, 0.996936),
    3: (388.0, 5.8, 3.2, INF, 91.4, 1.4, 26.146, 28.661, 4.5, 1.35, 73.266, 0.996919),
    4: (87.49, 4.6, 12.7, 664.8, 3.188, 31.431, 1.61, 1.271, 26.395, 16.389, 58.227, 0.999521),
    5: (136.91, 4.7, 7.0, 604.7, 63.44, 19.872, 7.9, 10.781, 22.154, 17.276, 57.34, 0.99883),
    6: (173.5, 4.9, 4.0, 576.7, 91.4, 1.4, 26.146, 18.302, 14.859, 22.067, 52.549, 0.997119),
}


def rows(d6, d17, d22, d23, d26, d33, d41, d43):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (106.849, 6.94, (1.48749, 70.2)),  # 1
        (1528.318, 0.15, None),
        (99.366, 2.7, (1.673, 38.3)),
        (55.827, 0.11, None),
        (56.015, 8.23, (1.43875, 95)),  # 5
        (149.104, d6, None),
        (-376.503, 1.0, (1.59522, 67.7)),
        (41.156, 1.8, None),
        (41.474, 3.8, (1.8081, 22.8)),
        (73.026, 2.0, None),  # 10
        (64.341, 1.2, (1.7495, 35.3)),
        (32.882, 6.7, (1.59349, 67)),
        (-206.741, 2.22, None),
        (-1120.071, 1.55, (1.53775, 74.7)),
        (54.72, 5.54, None),  # 15
        (-64.45, 1.55, (1.497, 81.6)),
        (-850.523, d17, None),
        (86.255, 5.44, (1.43875, 95)),
        (-65.826, 0.18, None),
        (205.209, 5.37, (1.72825, 28.5)),  # 20
        (-52.143, 1.6, (2.00069, 25.5)),
        (-235.987, d22, None),
        (INF, d23, None),  # 23: stop
        (-46.74, 1.4, (1.5927, 35.3)),
        (42.457, 3.87, (1.80518, 25.4)),  # 25
        (208.383, d26, None),
        (-2257.297, 2.72, (1.834, 37.2)),
        (-59.947, 0.16, None),
        (58.598, 5.64, (1.497, 81.6)),
        (-48.611, 1.4, (1.84666, 23.8)),  # 30
        (-364.741, 0.15, None),
        (70.167, 2.93, (1.7725, 49.6)),
        (315.507, d33, None),
        (221.215, 1.2, (1.95375, 32.3)),
        (31.294, 4.08, None),  # 35
        (-68.833, 2.53, (1.80518, 25.4)),
        (-28.56, 1.33, None),
        (-27.726, 1.2, (1.83481, 42.7)),
        (289.579, 3.3, None),
        (73.351, 4.11, (1.69895, 30.1)),  # 40
        (-83.066, d41, None),
        (INF, 1.5, (1.51633, 64.1)),
        (INF, d43, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11953662B2/table-17")
    lens.surfaces.add(index=0, thickness=distance)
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 41, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[40:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))

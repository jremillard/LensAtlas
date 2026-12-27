"""US8379309B2/embodiment-6: zoom lens, 17 elements, 103.001 to 290.988 mm, f/4.55 to 5.78.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d14, d19, d24, d30
    1: (103.001, 4.55042, 5.9189, 31.8584, 9.9086, 15.769, 4.9846, 15.537729),
    2: (173.1361, 5.20103, None, 68.7782, 10.1964, 8.0125, 0.9816, 15.909364),
    3: (290.9877, 5.78474, None, 76.8085, 10.8095, 0.9805, 1.2695, 38.10745),
}


def rows(d5, d14, d19, d24, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (99.0407, 5.0, (1.497, 81.6)),  # 1
        (INF, 0.2, None),
        (82.6349, 1.2793, (1.6765, 37.5)),
        (47.0067, 7.0, (1.497, 81.6)),
        (240.7296, d5, None),  # 5
        (32.9237, 0.9025, (1.60342, 38)),
        (22.4284, 2.9013, (1.5168, 64.2)),
        (104.4524, 5.7854, None),
        (-89.0708, 1.4032, (1.72342, 38)),
        (20.6491, 0.6236, None),  # 10
        (26.8179, 2.2611, (1.94595, 18)),
        (-206.2374, 0.8004, (1.90366, 31.3)),
        (23.2483, 5.8435, None),
        (INF, d14, None),  # 14: stop
        (43.0381, 5.9412, (1.497, 81.6)),  # 15
        (-31.0176, 0.2834, None),
        (26.0516, 0.9596, (1.68893, 31.2)),
        (13.9622, 4.7106, (1.497, 81.6)),
        (-111.1138, d19, None),
        (59.15, 1.0838, (1.85135, 40.1)),  # 20
        (17.227, 1.1572, None),
        (-80.8286, 3.0807, (1.72825, 28.3)),
        (-10.0731, 0.8, (1.72916, 54.7)),
        (42.0432, d24, None),
        (22.8143, 5.3566, (1.5168, 64.2)),  # 25
        (-17.9045, 2.5855, None),
        (-15.3621, 2.2932, (1.91082, 35.2)),
        (-54.17, 0.8194, None),
        (52.131, 2.6861, (1.72342, 38)),
        (175.7602, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8379309B2/embodiment-6")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

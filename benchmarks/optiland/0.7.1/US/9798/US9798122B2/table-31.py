"""US9798122B2/table-31: zoom lens, 22 elements, 102 to 293.01 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d22, d39
    1: (102.0, 4.1, 12.0, 2.82, 21.4, 5.59, 51.44, 57.998866),
    2: (200.0, 4.1, 6.1, 46.19, 11.95, 14.15, 8.97, 57.98316),
    3: (293.01, 4.1, 4.1, 62.39, 3.0, 14.06, 1.8, 57.993462),
}


def rows(d7, d15, d20, d22, d39):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (228.81, 2.5, (1.75644, 38.5)),  # 1
        (87.087, 9.11, (1.497, 81.6)),
        (497.653, 0.1, None),
        (95.881, 10.16, (1.43875, 95)),
        (-1266.274, 0.1, None),  # 5
        (132.012, 5.21, (1.59522, 67.7)),
        (300.0, d7, None),
        (671.932, 4.47, (1.8061, 33.3)),
        (-77.138, 2.0, (1.804, 46.6)),
        (52.126, 4.92, None),  # 10
        (-346.646, 2.0, (1.59522, 67.7)),
        (43.47, 5.5, (1.84666, 23.8)),
        (277.518, 3.46, None),
        (-58.495, 2.2, (1.788, 47.4)),
        (324.771, d15, None),  # 15
        (181.359, 4.11, (1.76891, 39.4)),
        (-129.882, 0.1, None),
        (172.12, 1.5, (1.84666, 23.8)),
        (54.037, 8.32, (1.618, 63.4)),
        (-89.399, d20, None),  # 20
        (-74.134, 1.8, (1.59284, 61.2)),
        (-163.435, d22, None),
        (37.363, 7.66, (1.53775, 74.7)),
        (-227.038, 0.83, None),
        (43.907, 5.0, (1.497, 81.6)),  # 25
        (142.408, 1.65, None),
        (-285.328, 2.0, (1.834, 37.2)),
        (42.548, 5.87, (1.56779, 39.4)),
        (10280.331, 0.27, None),
        (INF, 2.47, None),  # 30: stop
        (-291.361, 4.5, (1.80518, 25.4)),
        (-35.057, 2.0, (1.834, 37.2)),
        (36.455, 3.31, None),
        (54.317, 3.52, (1.51718, 55.9)),
        (-184.209, 27.43, None),  # 35
        (-25.646, 2.4, (1.83481, 42.7)),
        (-34.527, 0.1, None),
        (-1000.003, 3.5, (1.80079, 27.2)),
        (-126.422, d39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798122B2/table-31")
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

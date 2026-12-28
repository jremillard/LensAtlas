"""US9798122B2/table-13: zoom lens, 19 elements, 72.09 to 194 mm, f/2.9. Optiland 0.7.1.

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
    1: (72.09, 2.9, 17.2, 3.34, 27.03, 8.32, 29.4, 49.077527),
    2: (100.0, 2.9, 12.3, 19.94, 21.66, 10.85, 15.64, 49.076009),
    3: (194.0, 2.9, 6.2, 41.62, 4.0, 20.67, 1.8, 49.081538),
}


def rows(d8, d16, d21, d23, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (284.981, 2.3, (1.834, 37.2)),  # 1
        (80.213, 0.2, None),
        (81.057, 8.62, (1.497, 81.6)),
        (300.0, 0.5, None),
        (94.614, 11.57, (1.43875, 95)),  # 5
        (-274.209, 0.2, None),
        (84.888, 7.74, (1.59522, 67.7)),
        (354.044, d8, None),
        (-685.283, 5.19, (1.90366, 31.3)),
        (-56.726, 1.4, (1.816, 46.6)),  # 10
        (56.726, 5.17, None),
        (-106.259, 1.33, (1.59282, 68.6)),
        (50.357, 6.21, (1.80518, 25.4)),
        (-223.458, 2.25, None),
        (-63.763, 1.1, (1.83481, 42.7)),  # 15
        (213.349, d16, None),
        (165.322, 6.21, (1.804, 46.6)),
        (-68.979, 0.2, None),
        (-270.455, 6.64, (1.497, 81.6)),
        (-46.78, 1.35, (1.84666, 23.8)),  # 20
        (-93.561, d21, None),
        (-59.854, 1.5, (1.6134, 44.3)),
        (-138.244, d23, None),
        (INF, 1.2, None),  # 24: stop
        (35.217, 8.18, (1.59522, 67.7)),  # 25
        (-576.72, 1.82, None),
        (35.653, 4.58, (1.43875, 95)),
        (95.396, 1.82, None),
        (-304.825, 1.3, (1.7859, 44.2)),
        (35.879, 16.47, None),  # 30
        (83.169, 5.83, (1.59522, 67.7)),
        (-83.169, 10.52, None),
        (-28.225, 1.3, (1.816, 46.6)),
        (-102.912, 0.2, None),
        (-463.847, 3.66, (1.90366, 31.3)),  # 35
        (-73.218, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798122B2/table-13")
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

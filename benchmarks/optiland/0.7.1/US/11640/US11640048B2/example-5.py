"""US11640048B2/example-5: zoom lens, 13 elements, 56.67 to 242.49 mm, f/4.31 to 7.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d6, d12, d17, d19, d22
    1: (56.67, 4.31, 13.55, 3.01, 26.07, 20.2, 13.25, 7.84, 13.85),
    2: (105.86, 5.34, 7.35, 32.98, 20.47, 15.18, 8.34, 9.56, 27.67),
    3: (242.49, 7.1, 3.22, 58.01, 2.97, 11.48, 1.49, 13.67, 51.61),
}


def rows(d3, d6, d12, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (56.985, 1.65, (1.83481, 42.7)),  # 1
        (39.045, 5.95, (1.497, 81.5)),
        (-279.156, d3, None),
        (-76.959, 0.99, (1.804, 46.5)),
        (18.668, 2.91, (1.90366, 31.3)),  # 5
        (53.245, d6, None),
        (109.956, 1.0, (2.001, 29.1)),
        (24.844, 3.71, (1.48749, 70.2)),
        (-123.942, 0.19, None),
        (32.736, 2.73, (1.80518, 25.4)),  # 10
        (1295.532, 7.07, None),
        (INF, d12, None),  # 12: stop
        (129.135, 1.0, (2.00069, 25.5)),
        (27.579, 4.7, (1.51823, 58.9)),
        (-33.552, 0.2, None),  # 15
        (29.417, 2.67, (1.58913, 61.1)),
        (150.654, d17, None),
        (51.89, 1.0, (1.618, 63.4)),
        (19.334, d19, None),
        (-34.679, 1.0, (1.6779, 55.3)),  # 20
        (27.642, 8.66, (1.84666, 23.8)),
        (311.069, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11640048B2/example-5")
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

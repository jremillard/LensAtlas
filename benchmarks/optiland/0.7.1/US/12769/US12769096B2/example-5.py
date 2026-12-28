"""US12769096B2/example-5: zoom lens, 17 elements, 73 to 194.7 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d12, d26, d29
    1: (73.0, 4.1, 16.51, 6.41, 27.93, 5.37, 73.57),
    2: (109.97, 4.1, 11.13, 19.33, 15.01, 9.61, 69.32),
    3: (194.7, 4.1, 6.34, 34.28, 0.05, 3.15, 75.78),
}


def rows(d5, d12, d26, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (161.253, 5.82, (1.497, 81.5)),  # 1
        (-320.813, 0.2, None),
        (53.948, 1.7, (1.72825, 28.5)),
        (39.505, 11.98, (1.497, 81.5)),
        (275.101, d5, None),  # 5
        (3664.345, 0.8, (1.6968, 55.5)),
        (30.724, 10.43, None),
        (-49.316, 0.7, (1.497, 81.5)),
        (72.002, 3.59, None),
        (53.349, 3.89, (1.71338, 26)),  # 10
        (-98.322, 0.7, (1.85144, 40.8)),
        (137.147, d12, None),
        (84.795, 3.68, (1.762, 40.1)),
        (-68.92, 1.2, (1.963, 24.1)),
        (-211.479, 1.4, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (55.767, 1.0, (1.863, 41.5)),
        (32.325, 5.5, (1.497, 81.5)),
        (-81.243, 2.21, None),
        (-50.125, 1.3, (1.59349, 67)),  # 20
        (-150.536, 25.76, None),
        (282.52, 2.93, (1.83481, 42.7)),
        (-63.197, 0.15, None),
        (62.805, 5.93, (1.497, 81.5)),
        (-50.191, 1.4, (2.001, 29.1)),  # 25
        (-785.392, d26, None),
        (152.251, 1.26, (1.95906, 17.5)),
        (249.861, 1.0, (1.48749, 70.2)),
        (32.261, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12769096B2/example-5")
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

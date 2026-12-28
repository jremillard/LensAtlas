"""US9213173B2/table-10: zoom lens, 14 elements, 82.4 to 156 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d25
    1: (82.4, 4.6, 18.8, 71.75, 5.0, 32.88, 94.924764),
    2: (105.0, 4.6, 14.8, 41.64, 9.72, 28.16, 99.62603),
    3: (156.0, 4.6, 10.0, 7.02, 19.73, 18.15, 109.645152),
}


def rows(d6, d14, d20, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (106.208, 2.5, (1.6968, 55.5)),  # 1
        (46.14, 8.99, None),
        (-1818.168, 2.5, (1.6968, 55.5)),
        (133.948, 0.2, None),
        (58.265, 5.25, (1.80518, 25.4)),  # 5
        (96.187, d6, None),
        (100.538, 7.83, (1.741, 52.7)),
        (-53.696, 2.0, (1.8061, 33.3)),
        (-239.97, 0.11, None),
        (89.314, 3.5, (1.6968, 55.5)),  # 10
        (119.038, 1.85, None),
        (60.103, 2.2, (1.56732, 42.8)),
        (24.931, 11.1, (1.497, 81.6)),
        (907.113, d14, None),
        (INF, 2.4, None),  # 15: stop
        (-94.582, 3.92, (1.84666, 23.8)),
        (-47.023, 2.0, (1.51823, 59)),
        (59.325, 3.0, None),
        (-125.0, 2.0, (1.48749, 70.2)),
        (125.0, d20, None),  # 20
        (-160.204, 4.7, (1.497, 81.6)),
        (-49.856, 0.1, None),
        (76.802, 8.0, (1.48749, 70.2)),
        (-50.609, 2.0, (1.8061, 40.9)),
        (-212.723, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9213173B2/table-10")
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

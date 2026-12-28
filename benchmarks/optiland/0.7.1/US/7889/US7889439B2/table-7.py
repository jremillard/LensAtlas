"""US7889439B2/table-7: zoom lens, 14 elements, 29.536 to 107.089 mm, f/4.11 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d25, d31
    1: (29.5364, 4.11, 16.205, 2.0, 9.191, 16.9515, 0.501133),
    2: (65.4997, 4.87, 7.115, 19.6062, 4.7496, 23.3655, 0.50209),
    3: (107.0894, 5.77, 4.395, 25.1011, 1.5, 31.0414, 0.503539),
}


def rows(d5, d12, d25, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (234.2875, 0.95, (1.834, 37.16)),  # 1
        (47.9733, 3.0, (1.49782, 82.52)),
        (-67.6099, 3.99, None),
        (39.4608, 2.4, (1.49782, 82.52)),
        (-1268.7397, d5, None),  # 5
        (-118.4337, 0.8, (1.755, 52.32)),
        (35.2574, 0.9, None),
        (-38.6035, 0.8, (1.72, 50.23)),
        (14.0729, 2.15, (1.84666, 23.78)),
        (-1793.3532, 1.0, None),  # 10
        (-19.9098, 0.8, (1.755, 52.32)),
        (287.2798, d12, None),
        (INF, 0.5, None),  # 13: stop
        (130.0681, 2.2, (1.49782, 82.52)),
        (-21.0703, 0.1, None),  # 15
        (25.0108, 3.5, (1.603, 65.44)),
        (-13.7558, 0.8, (1.80384, 33.89)),
        (144.9113, 0.1, None),
        (13.1441, 2.7, (1.618, 63.33)),
        (-300.7928, 7.2, None),  # 20
        (-38.5116, 0.8, (1.8061, 40.92)),
        (7.0874, 3.5, (1.62004, 36.26)),
        (-15.7257, 2.0, None),
        (-8.398, 1.2, (1.755, 52.32)),
        (-14.8336, d25, None),  # 25
        (INF, 1.0, (1.5168, 64.12)),
        (INF, 1.5, None),
        (INF, 1.87, (1.5168, 64.12)),
        (INF, 0.4, None),
        (INF, 0.7, (1.5168, 64.12)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7889439B2/table-7")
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

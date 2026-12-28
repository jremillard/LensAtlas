"""US7889439B2/table-17: zoom lens, 13 elements, 30 to 107.089 mm, f/4.16 to 5.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d29
    1: (29.9999, 4.16, 15.97, 2.0, 10.216, 17.9247, 0.487116),
    2: (66.4434, 4.89, 7.025, 21.653, 5.1472, 24.0759, 0.484199),
    3: (107.0887, 5.68, 4.395, 27.9021, 1.5, 30.738, 0.480698),
}


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (273.7117, 0.95, (1.834, 37.16)),  # 1
        (55.6806, 3.0, (1.49782, 82.52)),
        (-68.2296, 4.57, None),
        (40.7804, 2.21, (1.49782, 82.52)),
        (389.8809, d5, None),  # 5
        (-37.6582, 1.92, (1.84666, 23.78)),
        (-13.8724, 0.8, (1.56384, 60.66)),
        (24.1738, 1.69, None),
        (-13.0806, 0.8, (1.62041, 60.29)),
        (-322.7438, d10, None),  # 10
        (INF, 0.5, None),  # 11: stop
        (48.0311, 2.08, (1.497, 81.54)),
        (-33.861, 0.1, None),
        (26.7689, 3.28, (1.603, 65.44)),
        (-12.8497, 0.8, (1.80384, 33.89)),  # 15
        (339.1966, 0.1, None),
        (14.2282, 2.7, (1.618, 63.33)),
        (-74.4328, 6.7, None),
        (-60.3246, 0.8, (1.83481, 42.71)),
        (6.9024, 3.5, (1.62004, 36.26)),  # 20
        (-15.8495, 1.2, None),
        (-8.8529, 1.2, (1.788, 47.37)),
        (-16.7933, d23, None),
        (INF, 1.0, (1.5168, 64.12)),
        (INF, 1.5, None),  # 25
        (INF, 1.87, (1.5168, 64.12)),
        (INF, 0.4, None),
        (INF, 0.7, (1.5168, 64.12)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7889439B2/table-17")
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

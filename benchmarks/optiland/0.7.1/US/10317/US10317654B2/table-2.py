"""US10317654B2/table-2: zoom lens, 12 elements, 56.6 to 194 mm, f/4.12 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d21
    1: (56.6, 4.12, 14.25, 3.0, 34.644, 7.717, 39.020465),
    2: (135.0, 5.03, None, 31.28, 12.104, 12.876, 52.663784),
    3: (194.0, 5.86, None, 36.518, 1.5, 12.53, 65.842888),
}


def rows(d3, d8, d10, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (63.095, 1.5, (1.80518, 25.45)),  # 1
        (41.791, 7.123, (1.58913, 61.22)),
        (-386.418, d3, None),
        (479.014, 3.954, (1.80518, 25.45)),
        (-32.519, 1.1, (1.72916, 54.61)),  # 5
        (59.138, 3.181, None),
        (-37.896, 1.1, (1.804, 46.6)),
        (743.156, d8, None),
        (114.932, 2.9, (1.49782, 82.57)),
        (-47.146, d10, None),  # 10
        (INF, 0.1, None),  # 11: stop
        (32.029, 4.395, (1.603, 65.44)),
        (-34.3, 1.1, (1.80518, 25.45)),
        (-459.609, 15.385, None),
        (-63.416, 3.199, (1.85026, 32.35)),  # 15
        (-16.491, 1.1, (1.755, 52.34)),
        (44.329, 5.586, None),
        (92.872, 2.697, (1.71999, 50.26)),
        (-40.382, 8.116, None),
        (-22.0, 1.4, (1.801, 34.92)),  # 20
        (-35.076, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10317654B2/table-2")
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

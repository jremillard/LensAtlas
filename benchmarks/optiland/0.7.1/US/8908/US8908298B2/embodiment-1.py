"""US8908298B2/embodiment-1: zoom lens, 14 elements, 15.3 to 44.1 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d25, d29
    1: (15.3, 2.8, 17.3, 9.94, 5.53, 4.656, 12.279, 0.526116),
    2: (26.0, 3.3, 10.1, 20.139, 2.925, 2.016, 16.113, 0.523793),
    3: (44.1, 3.6, 5.9, 31.784, 1.25, 0.6, 17.53, 0.523741),
}


def rows(d5, d12, d16, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (167.433, 1.0, (1.834, 37.3)),  # 1
        (45.146, 4.465, (1.497, 81.6)),
        (-80.907, 1.565, None),
        (31.901, 3.48, (1.497, 81.6)),
        (100.848, d5, None),  # 5
        (-103.008, 0.9, (1.72916, 54.7)),
        (15.933, 0.943, None),
        (254.817, 1.0, (1.64853, 57.9)),
        (9.661, 2.282, (1.847, 23.8)),
        (55.564, 3.346, None),  # 10
        (-15.536, 0.9, (1.7, 55.7)),
        (106.94, d12, None),
        (INF, 1.0, None),  # 13: stop
        (29.456, 2.457, (1.48749, 70.3)),
        (-8.401, 0.9, (1.805, 36.7)),  # 15
        (-17.296, d16, None),
        (13.62, 2.714, (1.7674, 50.1)),
        (-144.276, 0.1, None),
        (12.585, 2.436, (1.497, 81.6)),
        (-40.079, 1.4, (1.77543, 37)),  # 20
        (8.987, 1.286, None),
        (31.383, 3.58, (1.83251, 42.7)),
        (-20.595, 1.455, None),
        (-8.341, 3.029, (1.847, 23.8)),
        (-12.048, d25, None),  # 25
        (INF, 0.55, (1.51633, 64.1)),
        (INF, 2.02, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908298B2/embodiment-1")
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

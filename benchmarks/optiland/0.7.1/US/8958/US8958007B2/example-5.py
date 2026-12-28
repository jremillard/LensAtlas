"""US8958007B2/example-5: zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d21
    1: (18.5, 3.6, 36.44, 36.33, 4.68, 2.57, 35.58),
    2: (31.11, 4.47, 23.7, 13.42, 4.76, 2.5, 48.35),
    3: (50.0, 5.8, 15.28, 0.78, 4.87, 2.38, 67.51),
}


def rows(d8, d10, d12, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (310.436, 3.3, (1.48749, 70.2)),  # 1
        (-230.483, 0.5, None),
        (45.088, 1.5, (1.713, 53.9)),
        (20.159, 6.05, None),
        (97.112, 1.2, (1.804, 46.6)),  # 5
        (18.611, 5.05, None),
        (22.392, 3.2, (1.78472, 25.7)),
        (41.867, d8, None),
        (43.537, 2.0, (1.51633, 64.1)),
        (-142.905, d10, None),  # 10
        (-33.034, 0.9, (1.7725, 49.6)),
        (-107.007, d12, None),
        (30.085, 3.0, (1.6779, 55.3)),
        (-48.521, 1.04, None),
        (INF, 0.96, None),  # 15: stop
        (20.035, 2.5, (1.60311, 60.6)),
        (125.173, 0.96, None),
        (-44.652, 2.27, (1.738, 32.3)),
        (16.582, 3.66, None),
        (79.003, 2.5, (1.51742, 52.4)),  # 20
        (-24.691, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8958007B2/example-5")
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

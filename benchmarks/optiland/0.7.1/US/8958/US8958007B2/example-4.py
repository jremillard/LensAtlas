"""US8958007B2/example-4: zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d19, d21
    1: (18.5, 3.6, 36.44, 34.53, 5.12, 2.05, 4.47, 35.4),
    2: (30.98, 4.4, 23.79, 12.66, 5.49, 1.67, 3.87, 48.41),
    3: (50.0, 5.8, 15.28, 1.02, 6.05, 1.11, 2.98, 67.93),
}


def rows(d8, d10, d12, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (250.873, 3.3, (1.48749, 70.2)),  # 1
        (-262.904, 0.5, None),
        (40.809, 1.5, (1.713, 53.9)),
        (19.223, 7.02, None),
        (224.619, 1.2, (1.804, 46.6)),  # 5
        (19.278, 5.31, None),
        (24.298, 3.2, (1.78472, 25.7)),
        (54.59, d8, None),
        (49.652, 2.0, (1.51633, 64.1)),
        (-97.997, d10, None),  # 10
        (-32.8, 0.9, (1.7725, 49.6)),
        (-94.332, d12, None),
        (29.029, 3.0, (1.62299, 58.2)),
        (-38.318, 1.04, None),
        (INF, 0.97, None),  # 15: stop
        (18.093, 2.5, (1.60311, 60.6)),
        (62.17, 0.77, None),
        (-43.475, 2.49, (1.738, 32.3)),
        (16.336, d19, None),
        (97.685, 2.5, (1.51742, 52.4)),  # 20
        (-23.503, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8958007B2/example-4")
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

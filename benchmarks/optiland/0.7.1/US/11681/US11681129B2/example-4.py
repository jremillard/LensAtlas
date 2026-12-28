"""US11681129B2/example-4: zoom lens, 9 elements, 3.42 to 8.56 mm, f/2.27 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d18
    1: (3.42, 2.27, 43.43, 11.07, 5.33),
    2: (5.99, 2.86, 28.41, 4.02, 8.34),
    3: (8.56, 3.5, 20.74, 1.2, 11.35),
}


def rows(d6, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (85.31, 0.6, (1.90366, 31.3)),  # 1
        (5.881, 2.41, None),
        (-25.859, 0.5, (1.6968, 55.5)),
        (11.897, 0.86, None),
        (12.166, 1.76, (1.92286, 18.9)),  # 5
        (240.196, d6, None),
        (INF, 0.1, None),  # 7: stop
        (10.211, 1.98, (1.497, 81.5)),
        (-12.724, 0.2, None),
        (-7.974, 0.4, (1.6727, 32.1)),  # 10
        (-21.519, 0.72, None),
        (9.888, 1.8, (1.497, 81.5)),
        (-19.716, 0.15, None),
        (7.197, 2.47, (1.84666, 23.8)),
        (4.497, 0.34, None),  # 15
        (10.251, 2.5, (1.62041, 60.3)),
        (-3.748, 0.5, (1.90525, 35)),
        (-11.434, d18, None),
        (INF, 0.8, (1.52, 61.4)),
        (INF, 0.36, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11681129B2/example-4")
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

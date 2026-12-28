"""US9213173B2/table-13: zoom lens, 13 elements, 92.7 to 174.6 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18, d23
    1: (92.7, 4.6, 16.9, 50.79, 4.75, 28.47, 94.19672),
    2: (125.0, 4.6, 12.5, 26.77, 14.29, 18.93, 103.732274),
    3: (174.6, 4.6, 8.9, 9.43, 26.99, 6.23, 116.438805),
}


def rows(d6, d14, d18, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (233.227, 2.0, (1.7725, 49.6)),  # 1
        (55.967, 9.31, None),
        (-1741.087, 2.0, (1.618, 63.4)),
        (131.615, 0.2, None),
        (69.429, 5.75, (1.80518, 25.4)),  # 5
        (150.627, d6, None),
        (179.177, 2.0, (1.8, 29.9)),
        (52.811, 9.9, (1.6968, 55.5)),
        (-143.444, 0.1, None),
        (48.133, 7.1, (1.618, 63.4)),  # 10
        (112.834, 5.81, None),
        (45.585, 2.0, (1.65844, 50.9)),
        (23.718, 10.0, (1.497, 81.6)),
        (45.752, d14, None),
        (INF, 10.05, None),  # 15: stop
        (-87.532, 5.0, (1.8061, 33.3)),
        (-24.997, 2.0, (1.72916, 54.7)),
        (73.31, d18, None),
        (-690.221, 4.78, (1.497, 81.6)),
        (-67.844, 0.1, None),  # 20
        (90.741, 7.96, (1.618, 63.4)),
        (-38.978, 1.8, (1.673, 38.2)),
        (-1261.634, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9213173B2/table-13")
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

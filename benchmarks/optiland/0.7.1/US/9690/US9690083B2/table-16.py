"""US9690083B2/table-16: zoom lens, 14 elements, 15.45 to 44.55 mm, f/2.9 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27
    1: (15.45, 2.9, 17.7, 2.5, 5.31, 9.59, 2.733919),
    2: (26.0, 3.4, 10.3, 9.56, 5.36, 2.49, 2.729479),
    3: (44.55, 3.5, 5.9, 14.67, 1.4, 1.33, 2.731982),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (28.808, 1.2, (1.8081, 22.8)),  # 1
        (21.433, 6.1, (1.497, 81.6)),
        (279.429, 4.42, None),
        (28.951, 3.2, (1.497, 81.6)),
        (199.646, d5, None),  # 5
        (INF, 0.9, (1.816, 46.6)),
        (17.532, 0.7, None),
        (-21.241, 1.0, (1.7725, 49.6)),
        (10.612, 2.45, (1.84666, 23.8)),
        (-139.01, 0.8, None),  # 10
        (-32.989, 0.9, (1.816, 46.6)),
        (74.911, d12, None),
        (INF, 1.0, None),  # 13: stop
        (175.856, 2.65, (1.762, 40.1)),
        (-9.259, 0.9, (1.85026, 32.3)),  # 15
        (-37.092, d16, None),
        (10.392, 4.35, (1.62041, 60.3)),
        (344.176, 0.1, None),
        (9.997, 3.5, (1.497, 81.6)),
        (-16.204, 1.0, (1.79952, 42.2)),  # 20
        (7.766, 0.45, None),
        (12.117, 4.55, (1.83481, 42.7)),
        (-18.232, 0.7, None),
        (-8.477, 4.55, (1.80518, 25.4)),
        (-22.81, 7.43, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9690083B2/table-16")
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

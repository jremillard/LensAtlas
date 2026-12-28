"""US11640048B2/example-2: zoom lens, 14 elements, 103.01 to 388.5 mm, f/5 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d14, d19, d25
    1: (103.01, 5.0, 11.86, 6.47, 30.69, 28.18, 26.16, 45.82),
    2: (200.0, 6.45, 6.17, 42.44, 16.51, 17.62, 17.76, 78.95),
    3: (388.5, 7.1, 3.19, 84.47, 4.6, 11.27, 2.32, 112.66),
}


def rows(d5, d8, d14, d19, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (77.669, 5.79, (1.48749, 70.2)),  # 1
        (463.451, 7.39, None),
        (100.246, 2.4, (1.804, 46.5)),
        (46.951, 7.86, (1.497, 81.5)),
        (351.536, d5, None),  # 5
        (-112.275, 1.28, (1.734, 51.5)),
        (24.869, 3.02, (1.90366, 31.3)),
        (52.139, d8, None),
        (-182.78, 1.29, (1.91082, 35.3)),
        (34.15, 4.91, (1.497, 81.5)),  # 10
        (-73.207, 0.19, None),
        (43.583, 3.52, (1.76182, 26.5)),
        (-1301.014, 1.97, None),
        (INF, d14, None),  # 14: stop
        (-81.734, 1.2, (1.8, 29.8)),  # 15
        (46.53, 6.81, (1.51823, 58.9)),
        (-38.903, 0.19, None),
        (62.953, 3.06, (1.7725, 49.6)),
        (-283.794, d19, None),
        (-131.11, 1.3, (1.48749, 70.2)),  # 20
        (54.266, 4.45, None),
        (1243.863, 2.72, (1.7552, 27.5)),
        (-60.113, 10.02, None),
        (-59.709, 1.3, (1.804, 46.5)),
        (155.743, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11640048B2/example-2")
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

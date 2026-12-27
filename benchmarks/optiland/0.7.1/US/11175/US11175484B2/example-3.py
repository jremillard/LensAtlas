"""US11175484B2/example-3: zoom lens, 18 elements, 72.1 to 194 mm, f/4.09 to 4.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d26, d30, d32
    1: (72.1, 4.09, 17.09, 2.0, 48.567, 3.92, 17.798, 55.222241),
    2: (99.9, 4.13, None, 18.794, 31.773, 6.471, 15.247, 55.223614),
    3: (194.0, 4.16, None, 48.567, 2.0, 7.964, 13.754, 55.224077),
}


def rows(d5, d12, d26, d30, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (141.1591, 4.5, (1.48749, 70.31)),  # 1
        (543.1898, 0.2, None),
        (85.6758, 2.0, (1.8061, 33.34)),
        (57.2066, 11.246, (1.497, 81.73)),
        (-1626.1596, d5, None),  # 5
        (93.228, 2.0, (1.834, 37.18)),
        (41.8983, 8.938, None),
        (-115.2692, 2.0, (1.6968, 55.52)),
        (44.2262, 4.356, (1.84666, 23.8)),
        (27715.432, 2.322, None),  # 10
        (-55.667, 1.5, (1.804, 46.6)),
        (-129.1012, d12, None),
        (49.0208, 4.818, (1.801, 34.92)),
        (-105.6641, 0.2, None),
        (48.2516, 5.297, (1.497, 81.73)),  # 15
        (-49.0156, 1.3, (1.902, 25.26)),
        (127.8612, 2.373, None),
        (INF, 9.279, None),  # 18: stop
        (-58.026, 3.765, (1.80518, 25.45)),
        (-21.3498, 1.2, (1.66755, 41.87)),  # 20
        (55.2645, 3.937, None),
        (953.3728, 1.2, (1.90366, 31.27)),
        (28.8503, 5.672, (1.603, 65.44)),
        (-48.6329, 0.2, None),
        (36.9235, 4.531, (1.7725, 49.62)),  # 25
        (-308.8274, d26, None),
        (-687.7351, 2.7, (1.71736, 29.57)),
        (-56.8272, 0.787, None),
        (-65.5667, 1.0, (1.6968, 55.52)),
        (28.2486, d30, None),  # 30
        (41.4926, 3.492, (1.603, 65.44)),
        (88.2133, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11175484B2/example-3")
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

"""US7796344B2/example-3: zoom lens, 13 elements, 41.33 to 194.527 mm, f/3.72 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d9, d13, d22, d24
    1: (41.3304, 3.71919, 15.7997, 2.4969, 17.1808, 14.3097, 24.0081, 17.8096),
    2: (89.7286, 5.10373, None, 30.6249, 2.6465, 9.7475, 14.2184, 36.1716),
    3: (194.5268, 5.99992, None, 41.5125, 13.0905, 1.4834, 2.0, 53.7187),
}


def rows(d5, d9, d13, d22, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (78.4259, 1.1998, (1.878, 38.2)),  # 1
        (46.7282, 6.0069, (1.497, 81.6)),
        (350.3843, 0.1936, None),
        (48.1705, 5.8426, (1.497, 81.4)),
        (1457.0962, d5, None),  # 5
        (-201.1925, 1.0, (1.7567, 36.3)),
        (30.5142, 9.3023, None),
        (42.7868, 2.1006, (1.82027, 29.7)),
        (-1708.7311, d9, None),
        (-45.9427, 0.7999, (1.755, 52.3)),  # 10
        (13.1303, 2.2231, (1.84666, 23.9)),
        (37.4912, 2.0007, None),
        (INF, d13, None),  # 13: stop
        (258.9119, 2.0942, (1.5938, 61.4)),
        (-31.3026, 0.1992, None),  # 15
        (269.9474, 4.0865, (1.5254, 70.5)),
        (-18.7703, 0.7996, (1.83918, 23.9)),
        (-167.7993, 9.5266, None),
        (-366.5887, 3.0991, (1.497, 81.6)),
        (-32.5503, 0.2002, None),  # 20
        (48.7851, 2.4773, (1.71852, 33.5)),
        (-551.0254, d22, None),
        (123.8526, 0.7743, (1.71371, 54.5)),
        (27.8044, d24, None),
        (INF, 4.1999, (1.5168, 64.2)),  # 25
        (INF, 1.20462, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7796344B2/example-3")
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

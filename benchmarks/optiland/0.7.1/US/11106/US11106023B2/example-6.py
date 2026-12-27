"""US11106023B2/example-6: zoom lens, 14 elements, 24.72 to 67.9 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d25
    1: (24.72, 4.0, 44.7, 2.0, 21.834, 4.82, 6.816, 13.027),
    2: (46.31, 4.09, None, 17.776, 7.167, 7.522, 4.114, 23.878),
    3: (67.9, 4.0, None, 29.427, 2.262, 10.636, 1.0, 31.619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 2.28397e-05, 5.52091e-08, -3.85159e-11, 3.96575e-13),
    11: (0.0, -1.0242e-05, -5.12185e-09, -2.80701e-11, -2.18997e-13),
    19: (0.0, -3.49441e-05, -2.07361e-07, 1.87328e-09, -1.7079e-11),
    22: (0.0, 7.106e-06, -6.76172e-08, 4.93526e-10, -2.53168e-12),
}  # fmt: skip


def rows(d3, d9, d18, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (60.32635, 2.039, (1.80809, 22.7)),  # 1
        (41.9792, 8.268, (1.755, 52.3)),
        (207.34902, d3, None),
        (1000.0, 2.0, (1.82886, 42.3)),
        (15.73567, 8.461, None),  # 5
        (-59.96573, 1.5, (1.49782, 82.6)),
        (49.78382, 0.15, None),
        (35.18437, 4.075, (1.98917, 26.2)),
        (1619.5804, d9, None),
        (INF, 1.5, None),  # 10: stop
        (25.5, 4.17, (1.55332, 71.7)),
        (-65.45591, 3.367, None),
        (-32.91804, 3.671, (1.83645, 42.6)),
        (-14.77178, 1.5, (1.94754, 27.1)),
        (-26.35178, 0.15, None),  # 15
        (26.26299, 1.5, (1.99662, 26.6)),
        (13.56251, 3.695, (1.64836, 33.2)),
        (37.92217, d18, None),
        (-45.13942, 1.5, (1.58313, 59.4)),
        (-55.10622, 4.314, None),  # 20
        (-45.22291, 5.0, (1.55332, 71.7)),
        (-17.65257, d22, None),
        (-60.30075, 8.069, (1.65648, 32.5)),
        (-15.5, 1.5, (1.75698, 36.7)),
        (290.03399, d25, None),  # 25
        (INF, 1.5, (1.5168, 64.1)),
        (INF, 0.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11106023B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
    # From surface 25, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

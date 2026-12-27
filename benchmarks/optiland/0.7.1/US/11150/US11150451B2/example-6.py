"""US11150451B2/example-6: zoom lens, 13 elements, 51.5 to 242.5 mm, f/4.49 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d18, d22, d24
    1: (51.5, 4.49, 16.5, 6.64, 42.959, 14.018, 5.885, 16.058259),
    2: (147.0, 5.12, None, 45.984, 11.661, 10.921, 16.936, 16.035095),
    3: (242.5, 6.35, None, 55.0, 2.493, 2.595, 41.414, 16.083038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -7.37913e-06, -5.05231e-09, -5.01437e-11, 1.59136e-13),
}  # fmt: skip


def rows(d5, d10, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (73.23242, 3.136, (1.48749, 70.3)),  # 1
        (128.12637, 0.15, None),
        (70.00768, 2.0, (1.8919, 37.1)),
        (44.09599, 6.484, (1.49782, 82.6)),
        (-346.69704, d5, None),  # 5
        (-144.15859, 1.5, (1.618, 63.3)),
        (69.26357, 1.742, None),
        (-59.86879, 1.5, (1.618, 63.3)),
        (39.22, 2.89, (1.80809, 22.8)),
        (116.35585, d10, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (22.82058, 4.27, (1.58313, 59.4)),
        (-352.54253, 9.345, None),
        (341.42758, 1.5, (1.95375, 32.3)),
        (17.61559, 3.948, (1.49782, 82.6)),  # 15
        (-89.90153, 9.738, None),
        (40.00424, 3.341, (1.62004, 36.4)),
        (-124.57218, d18, None),
        (-48.94477, 2.849, (1.64769, 33.7)),
        (-25.84032, 4.651, None),  # 20
        (-21.3256, 1.5, (1.618, 63.3)),
        (65.03472, d22, None),
        (-102.08397, 2.443, (1.48749, 70.3)),
        (-69.00838, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-6")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

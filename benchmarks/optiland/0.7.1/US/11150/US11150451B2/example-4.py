"""US11150451B2/example-4: zoom lens, 12 elements, 51.5 to 242.48 mm, f/4.49 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d23
    1: (51.5, 4.49, 16.3, 1.668, 44.006, 18.405, 20.072991),
    2: (146.99, 5.19, None, 40.693, 12.587, 11.365, 36.477807),
    3: (242.48, 6.35, None, 48.933, 2.432, 2.283, 65.18192),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -5.91135e-06, -4.94128e-09, 1.13438e-11, -9.44997e-14),
}  # fmt: skip


def rows(d5, d11, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (78.55125, 2.8, (1.48749, 70.3)),  # 1
        (111.14411, 0.15, None),
        (63.92316, 2.0, (1.91082, 35.2)),
        (42.96816, 7.327, (1.49782, 82.6)),
        (-291.62059, d5, None),  # 5
        (1504.0893, 1.5, (1.71476, 54.4)),
        (66.05775, 2.065, None),
        (-53.66495, 1.5, (1.618, 63.3)),
        (40.89287, 0.277, None),
        (42.28895, 2.955, (1.80809, 22.7)),  # 10
        (141.93243, d11, None),
        (INF, 1.0, None),  # 12: stop
        (25.82873, 4.154, (1.61881, 63.9)),
        (958.79702, 9.656, None),
        (116.29028, 1.5, (2.001, 29.1)),  # 15
        (21.19932, 4.178, (1.49782, 82.6)),
        (-79.1984, 7.501, None),
        (86.66199, 2.649, (1.78408, 26.5)),
        (-168.51191, d19, None),
        (-79.67614, 2.749, (1.80809, 22.7)),  # 20
        (-33.68051, 4.721, None),
        (-26.62702, 1.5, (1.83481, 42.7)),
        (109.98588, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-4")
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

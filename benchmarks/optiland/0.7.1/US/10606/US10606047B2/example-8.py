"""US10606047B2/example-8: zoom lens, 18 elements, 16.4 to 34 mm, f/2.82 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d24, d32
    1: (16.4, 2.82, 53.7, 24.76, 3.0, 10.436, 39.319),
    2: (24.5, 2.94, None, 10.384, 13.194, 5.904, 46.677),
    3: (34.0, 2.87, None, 2.515, 18.503, 1.2, 60.163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.40178e-06, -8.95764e-13, -3.96805e-12, 4.6792e-15),
    2: (-1.0, 7.02698e-06, 3.10152e-09, 4.96276e-11, -1.3672e-13),
    3: (0.0, -4.7976e-06, 4.18425e-09, -2.12106e-11, -4.47103e-14),
    24: (0.0, -2.30912e-06, 3.28341e-10, 7.64754e-12, -1.27403e-14),
    32: (0.0, 8.57278e-06, 4.99626e-09, 2.15301e-12, 9.13336e-15),
}  # fmt: skip


def rows(d8, d16, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (118.11493, 3.0, (1.7669, 46.9)),  # 1
        (18.50197, 15.261, None),
        (-116.4755, 1.7, (1.7669, 46.9)),
        (99.79733, 2.879, None),
        (-111.98406, 1.7, (1.497, 81.7)),  # 5
        (50.34852, 1.2, None),
        (48.79982, 5.385, (1.7552, 27.6)),
        (-178.95096, d8, None),
        (65.28171, 4.673, (1.64769, 33.7)),
        (-174.54058, 0.1, None),  # 10
        (48.60726, 1.0, (1.84666, 23.8)),
        (21.59175, 4.835, (1.60342, 38)),
        (70.71902, 5.472, None),
        (52.04753, 6.934, (1.497, 81.7)),
        (-32.71006, 1.4, (1.84666, 23.8)),  # 15
        (-47.15395, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-39.13637, 1.3, (1.90366, 31.3)),
        (45.27882, 0.1, None),
        (44.76406, 4.806, (1.84666, 23.8)),  # 20
        (-47.87829, 2.0, None),
        (-52.7676, 1.3, (1.804, 46.6)),
        (37.74504, 3.318, (1.80518, 25.4)),
        (146.86303, d24, None),
        (37.72449, 7.793, (1.497, 81.7)),  # 25
        (-39.14542, 0.1, None),
        (98.93544, 7.448, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (206.14892, 0.5, None),
        (59.16975, 6.27, (1.497, 81.7)),  # 30
        (-61.60359, 2.0, (1.8061, 41)),
        (-100.28613, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10606047B2/example-8")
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

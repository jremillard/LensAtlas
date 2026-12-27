"""US10606047B2/example-11: zoom lens, 18 elements, 16.4 to 34 mm, f/2.87 to 2.89. Optiland 0.7.1.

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
    1: (16.4, 2.87, 53.9, 25.6, 3.0, 12.0, 27.863),
    2: (23.5, 2.87, None, 11.386, 8.552, 6.202, 36.595),
    3: (34.0, 2.89, None, 2.0, 11.709, 1.2, 51.713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.17818e-06, -3.05356e-09, -5.29641e-12, 7.81141e-15),
    2: (-1.0, 1.43376e-05, -6.00725e-09, 1.0178e-10, -3.85607e-13),
    3: (0.0, -1.46582e-06, 3.27408e-09, 1.79731e-11, -1.64353e-13),
    24: (0.0, -1.60481e-06, 1.8552e-09, -5.72587e-12, 3.09532e-14),
    32: (0.0, 1.48992e-05, 5.55835e-09, 1.79775e-11, -2.72544e-15),
}  # fmt: skip


def rows(d8, d16, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (76.25229, 3.0, (1.7669, 46.9)),  # 1
        (16.79439, 13.642, None),
        (-200.0, 1.7, (1.7669, 46.9)),
        (75.03729, 3.177, None),
        (-125.54845, 1.7, (1.497, 81.7)),  # 5
        (49.12256, 1.2, None),
        (47.8542, 5.237, (1.7552, 27.6)),
        (-213.44096, d8, None),
        (52.27459, 3.866, (1.64769, 33.7)),
        (-201.45526, 0.1, None),  # 10
        (47.6564, 1.0, (1.84666, 23.8)),
        (20.62433, 4.835, (1.60342, 38)),
        (51.97288, 5.914, None),
        (36.30851, 6.943, (1.497, 81.7)),
        (-40.01236, 1.4, (1.84666, 23.8)),  # 15
        (-69.69258, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-66.13207, 3.276, (1.84666, 23.8)),
        (-27.82464, 0.125, None),
        (-27.46907, 1.3, (1.90366, 31.3)),  # 20
        (-76.81907, 1.5, None),
        (-75.57149, 1.3, (1.804, 46.6)),
        (27.59368, 4.056, (1.80518, 25.4)),
        (140.34715, d24, None),
        (32.39018, 7.345, (1.497, 81.7)),  # 25
        (-47.59659, 0.1, None),
        (43.4708, 8.151, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (204.99155, 0.5, None),
        (91.74629, 5.029, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (738.89001, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10606047B2/example-11")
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

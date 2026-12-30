"""Camera lens, 8 elements, 40 mm, f/3.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, object distance, d4, d12, d16
    1: (10.0004, INF, 8.57623, 1.19345, 38.999839),
    2: (10.2641, 96.9301, 8.50273, 25.76857, 38.999671),
    3: (10.5705, 57.3148, 8.3302, 50.64488, 38.999523),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-43.1761, 1.35e-05, -8.6054e-09, 1.9562e-10, -1.3612e-12),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (396.9772, 0.9, 1.603001),  # 1
        (15.2617, 5.4721, None),
        (33.4435, 1.6072, 1.697002),
        (113.4239, d4, None),
        (25.248, 4.9525, 1.73077),  # 5
        (-94.5888, 0.1, None),
        (150.3433, 1.3478, 1.548144),
        (23.0988, 1.3367, None),
        (INF, 1.6473, None),
        (-79.2718, 0.9, 1.755201),  # 10
        (33.0446, 3.8964, 1.5269),
        (-17.8207, d12, None),
        (23.7631, 3.0, 1.755201),
        (21.2531, 7.0818, None),
        (86.0327, 4.0, 1.62041),  # 15
        (146.2019, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8625209B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=20.12)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

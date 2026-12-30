"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d7, d12, d17, d22
    1: (5.13889, 32.66, 2.36, 11.42, 38.127137),
    2: (6.67925, 10.01, 7.71, 6.06, 55.664141),
    3: (9.2069, 2.53, 11.94, 1.83, 74.765556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.6205e-05, 5.9408e-08, -4.881e-11, 7.6103e-13),
}  # fmt: skip


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (115.5513, 1.9, 1.49782),  # 1
        (15.6014, 0.17, 1.55389),
        (13.3, 10.0, None),
        (-133.5569, 1.5, 1.62299),
        (42.8613, 1.1, None),  # 5
        (31.7364, 3.1, 1.78472),
        (69.7743, d7, None),
        (47.0699, 0.9, 1.84666),
        (23.168, 4.3, 1.51823),
        (-33.5773, 0.1, None),  # 10
        (21.1854, 1.8, 1.51823),
        (68.7047, d12, None),
        (INF, 2.9, None),
        (-28.6176, 2.75, 1.883),
        (-16.0039, 0.8, 1.603),  # 15
        (60.5383, 5.5, None),
        (INF, d17, None),
        (INF, 3.2, 1.51742),
        (-29.7894, 0.1, None),
        (87.8028, 5.7, 1.52249),  # 20
        (-17.252, 1.3, 1.85026),
        (-54.2138, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7920341B2/example-2")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""US7920334B2/table-1: zoom lens, 7 elements, 5.15 to 19.4 mm, f/2.82 to 6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d18
    1: (5.15, 2.82, 38.51, 14.15193, 4.92724, 0.599866),
    2: (9.3, 3.76, None, 6.09446, 9.39004, 0.59972),
    3: (19.4, 6.07, None, 0.88877, 20.2513, 0.599142),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8643, 2.1881e-04, 4.5965e-06, -1.606e-07, 2.5421e-09),
    6: (-0.3971, -2.7304e-05, 2.2603e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (51.6817, 1.2, (1.80139, 45.46)),  # 1
        (4.6546, 2.45, None),
        (9.4043, 1.8, (1.84666, 23.78)),
        (21.4805, d4, None),
        (INF, -0.4, None),  # 5: stop
        (5.9519, 1.4, (1.79112, 45.21)),
        (46.7559, 0.1, None),
        (5.329, 1.55, (1.71999, 50.24)),
        (-6438.2656, 0.4, (2.0033, 28.27)),
        (3.6201, 0.6, None),  # 10
        (19.9676, 1.35, (1.48749, 70.45)),
        (-11.7764, d12, None),
        (15.6366, 1.45, (1.603, 65.47)),
        (-160.2862, 2.14786, None),
        (INF, 0.25, (1.5168, 64.12)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.12)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7920334B2/table-1")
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

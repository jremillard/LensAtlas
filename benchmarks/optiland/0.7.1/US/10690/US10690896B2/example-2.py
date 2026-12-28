"""US10690896B2/example-2: zoom lens, 13 elements, 18.5 to 53.4 mm, f/3.64 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d8, d10, d15, d19, d23
    1: (18.5, 3.64, 40.305, 35.5, 6.1, 5.11, 0.95, 6.85, 40.477944),
    2: (35.0, 4.7, None, 13.0, 9.67, 1.55, 3.6, 4.2, 57.6442),
    3: (53.4, 5.84, None, 3.0, 10.06, 1.15, 6.5, 1.3, 74.64937),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.72915e-05, 4.86464e-08, -1.24525e-10, 4.71298e-13),
    21: (-1.0, 3.10082e-05, 1.62502e-09, -1.149e-10, 1.87133e-13),
}  # fmt: skip


def rows(d6, d8, d10, d15, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (58.61, 1.3, (1.5168, 63.88)),  # 1
        (18.7, 0.15, (1.56093, 36.64)),
        (16.7, 12.36, None),
        (-539.76, 1.2, (1.63854, 55.34)),
        (21.43, 5.0, (1.84666, 23.78)),  # 5
        (43.93, d6, None),
        (76.2, 1.7, (1.48749, 70.31)),
        (-74.28, d8, None),
        (-33.55, 0.79, (1.7725, 49.62)),
        (-126.41, d10, None),  # 10
        (49.8, 3.33, (1.48749, 70.31)),
        (-30.52, 0.1, None),
        (23.62, 3.51, (1.48749, 70.31)),
        (-29.49, 0.8, (1.84666, 23.8)),
        (-75.25, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (-51.95, 2.42, (1.7552, 27.57)),
        (-15.57, 0.9, (1.70154, 41.02)),
        (45.98, d19, None),
        (96.48, 1.37, (1.52444, 56.21)),  # 20
        (88.5, 1.5, None),
        (-58.97, 2.38, (1.5168, 63.88)),
        (-21.7, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10690896B2/example-2")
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

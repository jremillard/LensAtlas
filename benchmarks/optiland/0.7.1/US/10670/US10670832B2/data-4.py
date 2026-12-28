"""US10670832B2/data-4: zoom lens, 18 elements, 24.72 to 101.84 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d27, d29, d31, d33
    1: (24.72, 4.12, 41.19, 0.7, 21.6, 1.4, 11.31, 0.8, 18.61),
    2: (49.56, 4.12, 23.59, 14.98, 9.79, 2.83, 9.88, 12.98, 21.13),
    3: (101.84, 4.12, 11.99, 33.92, 2.38, 1.4, 11.31, 16.63, 32.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 5.44309e-06, -7.81877e-08, 4.09833e-10, -3.15614e-12, 1.13264e-14),
    9: (0.0, -7.87376e-06, -6.58579e-08, 0.0, 0.0, 0.0),
    26: (0.0, -3.16553e-05, 1.40135e-08, -8.75482e-10, 2.78385e-12, 0.0),
    27: (0.0, 1.2765e-05, -5.00772e-08, -4.02706e-10, 5.82883e-13, 0.0),
    30: (0.0, -1.0203e-04, 2.87476e-07, -6.77352e-10, -6.14238e-12, 2.82175e-14),
    31: (0.0, -9.26945e-05, 4.17996e-07, -1.82148e-09, 4.35626e-12, -4.04031e-15),
}  # fmt: skip


def rows(d5, d13, d27, d29, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (247.511, 1.8, (1.8081, 22.8)),  # 1
        (91.971, 6.53, (1.72916, 54.7)),
        (6789.826, 0.15, None),
        (49.729, 6.97, (1.72916, 54.7)),
        (125.781, d5, None),  # 5
        (67.165, 1.25, (1.95375, 32.3)),
        (15.126, 8.3, None),
        (-34.796, 1.1, (1.58313, 59.4)),
        (76.645, 0.15, None),
        (41.877, 5.12, (1.8081, 22.8)),  # 10
        (-38.453, 0.88, None),
        (-25.711, 1.0, (1.804, 46.6)),
        (-84.353, d13, None),
        (INF, 0.3, None),  # 14: stop
        (48.681, 2.23, (1.91082, 35.3)),  # 15
        (-877.673, 0.15, None),
        (20.643, 1.0, (1.95375, 32.3)),
        (12.996, 6.97, (1.59522, 67.7)),
        (-857.036, 1.33, None),
        (-169.496, 0.8, (1.74951, 35.3)),  # 20
        (15.672, 2.8, (2.00069, 25.5)),
        (29.419, 3.79, None),
        (77.23, 0.75, (1.78472, 25.7)),
        (18.773, 3.61, (1.497, 81.5)),
        (-856.795, 0.15, None),  # 25
        (23.865, 6.85, (1.58313, 59.4)),
        (-24.974, d27, None),
        (163.393, 0.75, (1.72916, 54.7)),
        (23.58, d29, None),
        (-47.372, 1.5, (1.76802, 49.2)),  # 30
        (-615.292, d31, None),
        (-73.877, 4.74, (1.804, 46.6)),
        (-32.318, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10670832B2/data-4")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

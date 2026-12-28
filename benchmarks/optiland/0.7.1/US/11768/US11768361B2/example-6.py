"""US11768361B2/example-6: zoom lens, 21 elements, 28 to 220 mm, f/4.12 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d12, d21, d24, d29, d32, d35
    1: (28.0, 4.12, 34.16, 0.75, 24.14, 3.0, 11.68, 5.25, 8.48, 11.43),
    2: (70.0, 5.4, 17.18, 26.69, 11.38, 2.97, 5.61, 5.21, 12.35, 28.68),
    3: (220.0, 6.49, 5.62, 67.57, 2.35, 2.0, 1.0, 1.5, 27.9, 26.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -4.62964e-06, 4.48621e-08, 1.40226e-10, -3.60276e-13, 2.30562e-15),
    26: (0.0, 1.94445e-05, 4.39314e-08, 1.3814e-10, 1.74595e-13, 1.31257e-15),
}  # fmt: skip


def rows(d5, d12, d21, d24, d29, d32, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (110.902, 2.0, (1.90366, 31.3)),  # 1
        (70.024, 7.7, (1.497, 81.5)),
        (721.865, 0.15, None),
        (68.2, 7.25, (1.497, 81.5)),
        (606.641, d5, None),  # 5
        (606.644, 1.5, (1.8515, 40.8)),
        (25.291, 4.16, None),
        (-101.202, 1.4, (1.53775, 74.7)),
        (29.065, 3.84, (1.89286, 20.4)),
        (-764.565, 1.45, None),  # 10
        (-45.176, 1.2, (1.83481, 42.7)),
        (176.271, d12, None),
        (INF, 0.4, None),  # 13: stop
        (34.823, 3.18, (1.58144, 40.8)),
        (-70.817, 0.2, None),  # 15
        (30.878, 3.55, (1.60342, 38)),
        (-56.409, 1.0, (1.95375, 32.3)),
        (38.938, 1.02, None),
        (39.816, 1.0, (2.001, 29.1)),
        (20.275, 3.83, (1.717, 47.9)),  # 20
        (-71.673, d21, None),
        (-26.968, 2.9, (1.9165, 31.6)),
        (-13.925, 1.0, (1.801, 35)),
        (-297.709, d24, None),
        (55.1, 5.35, (1.58313, 59.4)),  # 25
        (-36.088, 2.85, None),
        (138.847, 1.5, (1.85478, 24.8)),
        (47.891, 9.99, (1.43875, 94.7)),
        (-26.107, d29, None),
        (4536.734, 4.25, (2.00069, 25.5)),  # 30
        (-29.924, 1.35, (1.8919, 37.1)),
        (35.629, d32, None),
        (-23.054, 1.5, (1.9165, 31.6)),
        (-99.305, 5.29, (1.89286, 20.4)),
        (-33.974, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11768361B2/example-6")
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

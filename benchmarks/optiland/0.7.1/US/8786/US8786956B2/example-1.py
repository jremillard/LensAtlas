"""US8786956B2/example-1: zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d22
    1: (9.225, 3.6, 49.536, 21.026, 1.816, 3.738, 1.999286),
    2: (12.728, 4.011, None, 9.903, 4.27, 5.772, 1.999235),
    3: (17.55, 4.627, None, 2.214, 6.827, 9.612, 1.999237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.07354e-04, -7.59821e-07, 3.63835e-09, -1.14626e-11, 2.14451e-14, -1.82714e-17),
    2: (0.0, 9.53625e-05, -3.07547e-07, -6.67777e-09, 7.05142e-11, -3.40278e-13, 5.63241e-16),
    16: (0.0, 1.68643e-04, -4.76506e-07, 3.84846e-08, -9.55851e-10, 7.45116e-12, 0.0),
}  # fmt: skip


def rows(d6, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (202.418, 2.6, (1.8086, 40.41)),  # 1
        (17.361, 7.023, None),
        (-49.667, 1.2, (1.6968, 55.48)),
        (15.16, 4.932, None),
        (29.015, 2.785, (1.90366, 31.31)),  # 5
        (4533.499, d6, None),
        (14.42, 1.988, (1.51742, 52.16)),
        (-140.565, 1.5, None),
        (INF, 7.229, None),  # 9: stop
        (-13.148, 1.4, (1.90366, 31.31)),  # 10
        (-44.448, 0.3, None),
        (12.256, 0.7, (1.83481, 42.72)),
        (8.499, 4.638, (1.497, 81.61)),
        (-18.648, 0.3, None),
        (39.681, 2.0, (1.58313, 59.38)),  # 15
        (-753.937, d16, None),
        (38.598, 0.8, (1.8061, 40.73)),
        (17.875, d18, None),
        (44.781, 2.526, (1.48749, 70.45)),
        (-147.013, 11.0, None),  # 20
        (INF, 3.0, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8786956B2/example-1")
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

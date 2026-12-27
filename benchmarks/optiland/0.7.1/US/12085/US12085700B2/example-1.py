"""US12085700B2/example-1: zoom lens, 13 elements, 16.553 to 33.878 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d17, d20, d23
    1: (16.5534, 4.12005, 53.5677, 27.6237, 1.0, 8.0528, 17.509255),
    2: (24.1174, 4.10925, None, 11.5454, 0.9291, 8.6826, 25.976951),
    3: (33.8782, 4.12028, None, 1.9767, 0.1511, 10.1353, 37.664132),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (-0.860744, -1.09058e-05, -3.39948e-08, -7.35568e-11, 1.89948e-13, -8.19926e-16, 0.0),
    10: (0.0, -1.01233e-05, -8.60053e-08, 2.86697e-09, -2.94258e-11, 1.68258e-13, 0.0),
    11: (0.0, 1.58943e-05, 2.92108e-08, -5.38824e-10, 3.70371e-11, -4.51108e-13, 2.42691e-15),
    16: (0.0, -2.3515e-05, 1.19948e-07, -3.24297e-09, 1.40767e-11, 2.15242e-13, -2.59066e-15),
    17: (0.0, -1.50992e-05, -8.96894e-08, -2.74366e-09, 2.94693e-11, -3.11976e-13, 0.0),
}  # fmt: skip


def rows(d9, d17, d20, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (61.3031, 2.3, (1.69144, 53.6)),  # 1
        (18.8849, 9.3, None),
        (41.15, 1.75, (1.71181, 52.5)),
        (20.2786, 0.07, (1.51122, 59.6)),
        (14.437, 11.04, None),  # 5
        (-30.4617, 1.2, (1.48749, 70.4)),
        (-42.8307, 0.23, None),
        (49.248, 3.9, (1.7296, 26.2)),
        (-2541.0738, d9, None),
        (22.9021, 5.8, (1.57469, 56)),  # 10
        (-51.3183, 2.83, None),
        (INF, 4.75, None),  # 12: stop
        (64.0609, 0.8, (1.90698, 30.3)),
        (10.5553, 5.0, (1.497, 81.6)),
        (96.1258, 3.55, None),  # 15
        (269.4121, 4.2, (1.58133, 46.5)),
        (-16.9007, d17, None),
        (57.2983, 3.25, (1.84666, 23.8)),
        (-39.6961, 1.0, (1.8104, 33.1)),
        (24.8695, d20, None),  # 20
        (35.8528, 6.0, (1.48749, 70.4)),
        (-47.9156, 1.2, (1.91082, 35.2)),
        (132.4575, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12085700B2/example-1")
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

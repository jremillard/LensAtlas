"""US8958007B2/example-1: zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d21
    1: (18.5, 3.6, 36.44, 35.06, 2.66, 1.74, 37.79),
    2: (31.23, 4.44, 23.63, 12.95, 3.0, 1.39, 50.64),
    3: (50.0, 5.8, 15.28, 1.27, 3.52, 0.88, 69.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -3.6271e-05, 1.40293e-08, -3.64554e-09, 4.3702e-11),
}  # fmt: skip


def rows(d8, d10, d12, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (174.849, 3.3, (1.51633, 64.1)),  # 1
        (-596.7, 0.5, None),
        (37.034, 1.5, (1.7725, 49.6)),
        (16.733, 7.18, None),
        (187.93, 1.2, (1.7725, 49.6)),  # 5
        (24.15, 4.68, None),
        (24.542, 3.2, (1.78472, 25.7)),
        (47.138, d8, None),
        (71.775, 2.0, (1.48749, 70.2)),
        (-154.298, d10, None),  # 10
        (-32.928, 0.9, (1.7725, 49.6)),
        (-218.827, d12, None),
        (25.357, 2.8, (1.60311, 60.6)),
        (-61.937, 1.04, None),
        (INF, 1.0, None),  # 15: stop
        (17.813, 2.5, (1.62299, 58.2)),
        (51.6, 3.12, None),
        (-84.742, 0.7, (1.738, 32.3)),
        (18.328, 2.46, None),
        (44.289, 2.5, (1.58313, 59.4)),  # 20
        (-34.47, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8958007B2/example-1")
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

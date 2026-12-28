"""US8625204B2/example-4: zoom lens, 7 elements, 5.12 to 39.17 mm, f/3.51 to 6.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15
    1: (5.12, 3.51, 33.04, 1.19, 23.41, 5.24, 3.71),
    2: (6.58, 3.67, 28.7, 3.03, 17.47, 4.49, 5.08),
    3: (39.17, 6.24, 5.65, 20.47, 0.7, 15.55, 4.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.03001, 3.35565e-04, 1.81345e-06, -9.10959e-09),
    9: (-0.78061, 1.21611e-03, -1.61993e-05, 2.81257e-05),
    10: (-7.0, 1.15353e-03, -7.26556e-06, 3.60647e-05),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (24.427, 0.6, (1.92286, 18.9)),  # 1
        (18.571, 2.35, (1.7725, 49.6)),
        (90.126, d3, None),
        (-73.756, 0.3, (1.80604, 40.8)),
        (5.789, 2.16, None),  # 5
        (9.351, 1.75, (1.95906, 17.5)),
        (15.293, d7, None),
        (INF, -0.4, None),  # 8: stop
        (4.014, 1.52, (1.58313, 59.4)),
        (61.92, 0.2, None),  # 10
        (4.145, 0.4, (1.94595, 18)),
        (3.009, 1.4, None),
        (INF, d13, None),
        (16.735, 1.09, (1.51633, 64.1)),
        (-16310.269, d15, None),  # 15
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.97, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8625204B2/example-4")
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

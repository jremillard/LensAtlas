"""US8325425B2/table-61: zoom lens, 8 elements, 6.457 to 42.241 mm, f/3.43 to 5.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.4574, 3.43301, 33.6879, 0.5, 16.7547, 3.9231, 5.9032, 0.494507),
    2: (16.4623, 3.85, None, 11.6929, 5.2707, 3.9579, 8.0996, 0.541755),
    3: (42.2414, 5.93349, None, 18.6778, 1.45, 18.3061, 2.6465, 0.506042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.83404e-05, 5.29405e-08, 1.02032e-09, 0.0),
    5: (-3.21567, 1.68391e-03, -3.0605e-05, 7.28861e-07, -5.38787e-09),
    9: (-0.345514, -2.0795e-05, 2.45075e-05, -6.29992e-06, 6.15382e-07),
    14: (0.0, 5.07793e-05, 3.47763e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (24.63915, 0.8, (1.92286, 20.9)),  # 1
        (17.69162, 2.9, (1.7725, 49.6)),
        (141.436, d3, None),
        (-74.12426, 0.95, (1.85976, 40.6)),
        (5.96172, 1.3966, None),  # 5
        (8.2621, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.65521, 2.5009, (1.80139, 45.4)),
        (11.21394, 0.5, (1.92286, 20.9)),  # 10
        (4.06867, 0.5, None),
        (11.22865, 1.5, (1.8042, 46.5)),
        (-68.81526, d13, None),
        (15.96294, 1.7, (1.8061, 40.7)),
        (-270.0127, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-61")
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

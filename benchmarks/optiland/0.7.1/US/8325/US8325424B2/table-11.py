"""US8325424B2/table-11: zoom lens, 8 elements, 5.147 to 24.248 mm, f/3.34 to 6.2. Optiland 0.7.1.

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
    1: (5.1466, 3.33816, 39.6377, 0.5, 14.5217, 1.908, 5.7131, 0.511017),
    2: (11.181, 4.20129, None, 6.7559, 5.5731, 6.0145, 5.8587, 0.484349),
    3: (24.2483, 6.20279, None, 11.866, 1.45, 15.8554, 2.4937, 0.491775),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.47762e-05, 5.09518e-08, -1.9497e-09, 1.59565e-11),
    4: (0.0, 2.31527e-04, -2.90013e-06, 1.68839e-08, -5.66432e-11),
    5: (-3.52458, 2.23158e-03, -4.5331e-05, 1.14427e-06, -1.66385e-08),
    9: (-0.307449, -2.4443e-04, -4.77575e-06, 7.41211e-07, 2.49143e-07),
    14: (0.0, -6.50732e-05, 1.3443e-05, -7.09989e-07, 1.38939e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (77.48544, 0.7, (2.14422, 17.5)),  # 1
        (42.37542, 2.5, (1.883, 40.8)),
        (-54.64303, d3, None),
        (-24.97959, 0.9, (1.85976, 40.6)),
        (5.4827, 0.9678, None),  # 5
        (7.81948, 1.7, (2.0017, 20.6)),
        (20.38775, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.85241, 2.5, (1.85976, 40.6)),
        (-19.04782, 0.4, (1.84666, 23.8)),  # 10
        (4.26231, 0.6, None),
        (37.18501, 1.5, (1.883, 40.8)),
        (-13.6692, d13, None),
        (-136.7389, 1.8, (1.8042, 46.5)),
        (-14.90167, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325424B2/table-11")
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

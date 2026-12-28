"""US8736973B2/example-7: zoom lens, 7 elements, 6.14 to 23.55 mm, f/2.06 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.14, 2.06, 33.55, 18.8, 2.24, 4.53),
    2: (14.83, 3.61, 17.32, 4.9, 12.22, 4.49),
    3: (23.55, 5.17, 11.11, 1.27, 22.19, 4.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -4.49743e-05, 1.06216e-06, -2.61882e-09, -3.48695e-11),
    2: (-2.58403, 6.32275e-04, -7.76044e-06, 1.78744e-07, -1.6028e-09),
    7: (-0.367173, -1.15919e-04, -5.75992e-07, -1.82951e-08, -3.70363e-10),
    8: (867.739, 4.71782e-06, 8.54371e-07, -1.48366e-08, -8.11189e-10),
    12: (0.629157, 1.10227e-05, 2.12241e-06, -5.60447e-07, 5.27399e-08),
    13: (453.415, 1.54792e-05, 3.90558e-07, -6.51412e-07, 5.9784e-08),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-7238.032, 1.3, (1.84954, 40.1)),  # 1
        (7.004, 2.38, None),
        (12.664, 2.05, (1.92286, 18.9)),
        (28.452, d4, None),
        (INF, 0.0, None),  # 5: stop
        (INF, 0.2, None),
        (7.272, 2.7, (1.76414, 49)),
        (307.763, 0.2, None),
        (8.423, 1.6, (1.883, 40.8)),
        (8.552, 0.4, (2.14352, 17.8)),  # 10
        (4.75, 3.15, None),
        (20.559, 1.6, (1.883, 40.8)),
        (405.354, 0.6, None),
        (INF, d14, None),
        (20.352, 1.8, (1.60311, 60.6)),  # 15
        (3086.124, d16, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.72, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736973B2/example-7")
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

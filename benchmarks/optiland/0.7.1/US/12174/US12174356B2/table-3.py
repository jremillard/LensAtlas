"""US12174356B2/table-3: zoom lens, 7 elements, 18.53 to 43.65 mm, f/4.53 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (18.53, 4.53, 33.78, 32.32, 29.45),
    2: (30.0, 5.43, 24.48, 11.91, 38.6),
    3: (43.65, 6.5, 17.38, 1.6, 49.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.42036e-04, 6.81082e-07, -1.27645e-09, -2.59087e-12),
    4: (0.0, -1.5447e-04, 8.17822e-07, -2.40245e-09, 7.64264e-13),
    14: (0.0, 3.90803e-05, 2.26763e-06, -3.71828e-08, 5.18172e-10),
    15: (0.0, 6.95347e-05, 1.53424e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (35.854, 1.0, (1.7725, 49.6)),  # 1
        (14.573, 7.47, None),
        (-1000.0, 1.7, (1.5311, 55.9)),
        (45.253, 0.4, None),
        (42.41, 2.16, (1.85478, 24.8)),  # 5
        (140.853, d6, None),
        (128.816, 1.73, (1.6779, 55.3)),
        (-46.174, 1.0, None),
        (INF, 1.5, None),  # 9: stop
        (15.569, 2.03, (1.883, 40.8)),  # 10
        (134.614, 1.58, None),
        (-133.172, 0.7, (1.84666, 23.8)),
        (17.103, 6.54, None),
        (-181.303, 2.43, (1.5311, 55.9)),
        (-26.048, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12174356B2/table-3")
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

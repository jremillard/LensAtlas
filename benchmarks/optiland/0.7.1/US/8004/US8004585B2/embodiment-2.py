"""US8004585B2/embodiment-2: zoom lens, 14 elements, 14.4 to 43.971 mm, f/3.61 to 5.49. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4, 3.60956, 40.5373, 0.5, 2.5839, 10.3985, 15.173322),
    2: (25.1643, 4.87199, None, 2.8614, 2.3994, 4.2145, 27.318375),
    3: (43.9713, 5.49083, None, 15.6225, 3.1538, 1.6, 33.304202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0662676, 2.73404e-05, 2.59552e-08, 6.74138e-10, -1.11287e-11),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (33.8333, 1.2, (1.84666, 23.8)),  # 1
        (20.7706, 0.01, (1.56732, 42.8)),
        (20.7706, 6.2859, (1.8042, 46.5)),
        (116.3928, d4, None),
        (38.7166, 0.7, (1.883, 40.8)),  # 5
        (8.8074, 4.8072, None),
        (-44.403, 0.7, (1.8042, 46.5)),
        (23.1154, 0.15, None),
        (15.4044, 3.1537, (1.84666, 23.8)),
        (-49.2105, d10, None),  # 10
        (-18.0148, 0.8, (1.8042, 46.5)),
        (-132.8538, d12, None),
        (48.6062, 2.0321, (1.51443, 63.3)),
        (-18.578, 3.0, None),
        (INF, 0.8, None),  # 15: stop
        (9.8131, 2.84, (1.49475, 69.6)),
        (-36.8006, 0.01, (1.56732, 42.8)),
        (-36.8006, 0.9693, (1.76995, 27.6)),
        (29.1622, 9.4676, None),
        (84.0733, 2.0838, (1.48749, 70.4)),  # 20
        (-20.12, 1.6846, None),
        (-8.4202, 0.8, (1.75221, 51.7)),
        (-15.6855, 0.15, None),
        (26.624, 2.3961, (1.54929, 46.8)),
        (6476.6787, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-2")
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

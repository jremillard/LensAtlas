"""US7961405B2/example-1: zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.88 to 6.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (4.43, 2.88, 36.73, 13.24, 3.29, 3.24),
    2: (10.29, 4.09, 20.64, 3.92, 10.18, 3.15),
    3: (20.85, 6.06, 10.53, 0.35, 22.42, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-107.33, 4.04232e-05, 1.9693e-06, -4.86549e-08, 2.57221e-10),
    2: (-2.49863, 1.45353e-03, -1.88947e-05, 6.50736e-07, -1.22778e-08),
    5: (-0.252946, -2.90139e-04, -6.10419e-06, 2.36183e-07, -1.70905e-08),
    14: (-921.809, 4.61945e-04, -3.30079e-05, 1.21214e-06, -1.83285e-08),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-70.635, 1.05, (1.84954, 40.1)),  # 1
        (5.476, 1.81, None),
        (9.457, 1.7, (1.92286, 18.9)),
        (20.952, d4, None),
        (5.724, 1.56, (1.84954, 40.1)),  # 5
        (75.396, 0.2, None),
        (7.154, 1.1, (1.6968, 55.5)),
        (-38.616, 0.4, (1.80518, 25.4)),
        (3.768, 0.81, None),
        (61.821, 0.9, (1.6968, 55.5)),  # 10
        (-16.566, 0.5, None),
        (INF, 0.0, None),  # 12: stop
        (INF, d13, None),
        (53.898, 1.7, (1.6935, 53.2)),
        (-19.698, d15, None),  # 15
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7961405B2/example-1")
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

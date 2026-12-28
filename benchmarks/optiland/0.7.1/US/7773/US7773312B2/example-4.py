"""US7773312B2/example-4: zoom lens, 7 elements, 4.69 to 22.76 mm, f/2.79 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.69, 2.79, 37.31, 13.29, 4.03, 3.67),
    2: (13.38, 4.81, 14.94, 3.05, 14.64, 2.17),
    3: (22.76, 7.0, 8.92, 0.76, 25.25, 0.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-10.9498, -1.04678e-04, 1.12939e-08, 7.6963e-08, -7.10839e-10),
    2: (-2.74281, 1.96745e-03, -5.11685e-05, 1.40415e-06, -1.05844e-09),
    6: (-0.254664, -2.37845e-04, 1.45202e-06, -6.74053e-07, 0.0),
    12: (-13.0561, 1.02781e-04, -4.3829e-06, 7.72529e-08, 0.0),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (71.612, 1.35, (1.84862, 40)),  # 1
        (5.028, 2.0, None),
        (8.068, 1.33, (1.94595, 18)),
        (12.04, d4, None),
        (INF, -0.49, None),  # 5: stop
        (4.025, 1.87, (1.80447, 40.9)),
        (7.339, 0.6, (1.71736, 29.5)),
        (3.374, 0.51, None),
        (8.437, 0.5, (1.84666, 23.9)),
        (4.287, 2.02, (1.741, 52.6)),  # 10
        (-19.762, d11, None),
        (23.127, 1.35, (1.62299, 58.2)),
        (89.039, d13, None),
        (INF, 0.72, (1.51633, 64.1)),
        (INF, 0.39, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7773312B2/example-4")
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

"""US9989742B2/table-12: zoom lens, 12 elements, 7.2 to 13.61 mm, f/3.51 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d2, d9, d21, d23
    1: (7.2, 3.51, 48.555, 3.753, 15.689, 8.795, 2.177976),
    2: (9.3, 3.84, None, 7.823, 9.189, 11.225, 2.178499),
    3: (13.61, 4.55, None, 10.234, 1.6, 16.403, 2.178175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.1413, 2.66088e-04, -1.52598e-06, 1.49703e-08, -7.82e-11),
    6: (-4.2267, 2.82881e-04, -1.25698e-06, 1.49915e-08, -1.65036e-11),
    21: (0.7548, 1.46866e-04, 5.96991e-07, 1.12606e-08, -7.38845e-11),
}  # fmt: skip


def rows(d2, d9, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (43.9692, 6.5093, (1.5168, 63.88)),  # 1
        (70.1229, d2, None),
        (32.9319, 1.6, (1.69412, 53.35)),
        (9.2229, 8.51, None),
        (-171.82, 1.0, (1.77387, 47.25)),  # 5
        (14.1608, 4.1, None),
        (70.3709, 1.0, (1.49782, 82.57)),
        (13.5161, 3.55, (1.834, 37.18)),
        (120.5189, d9, None),
        (65.9078, 1.35, (1.58144, 40.98)),  # 10
        (-47.4499, 3.924, None),
        (INF, 0.8, None),  # 12: stop
        (15.9664, 2.0, (1.49782, 82.57)),
        (-11.9898, 0.8, (1.744, 44.8)),
        (49.2044, 1.33, None),  # 15
        (14.864, 0.8, (1.85026, 32.35)),
        (11.0117, 3.15, (1.5168, 63.88)),
        (-19.0727, 4.44, None),
        (83.0724, 4.0, (1.49782, 82.57)),
        (-10.8705, 1.0, (1.77387, 47.25)),  # 20
        (-58.7999, d21, None),
        (INF, 2.79, (1.5168, 64.11)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9989742B2/table-12")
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

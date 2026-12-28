"""US8824059B2/table-13: zoom lens, 9 elements, 5.14 to 14.81 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 46.1, 4.721, 20.111, 9.314, 0.53014),
    2: (10.0, 3.7, 25.6, 3.491, 6.094, 15.153, 0.530981),
    3: (14.81, 4.6, 17.6, 3.274, 1.31, 20.72, 0.531011),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.497e-05, -2.593e-07, 8.86e-10),
    11: (0.0, -7.322e-05, -3.192e-06, 0.0),
    12: (0.0, 4.259e-04, -1.23e-05, 2.503e-07),
    16: (0.0, 6.298e-04, -1.952e-05, 0.0),
    17: (0.0, 7.105e-04, 4.132e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (26.098, 1.637, (1.83481, 37.1)),  # 1
        (23.574, 0.2, (1.52972, 42.7)),
        (16.883, 1.2, None),
        (31.286, 1.335, (1.804, 45.8)),
        (8.865, 3.198, None),  # 5
        (96.932, 1.1, (1.6968, 55.5)),
        (11.568, d7, None),
        (16.474, 2.484, (1.84666, 23.8)),
        (48.064, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.364, 4.726, (1.49856, 81.3)),
        (-37.019, 0.199, None),
        (16.966, 1.997, (1.497, 81.6)),
        (-18.087, 2.02, (1.834, 37.3)),
        (9.341, 0.614, None),  # 15
        (13.652, 2.035, (1.552, 68.9)),
        (-18.848, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8824059B2/table-13")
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

"""US8970967B2/example-6: zoom lens, 18 elements, 24.63 to 34.1 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d11, d13, d21
    1: (24.63, 3.6, 39.4, 6.2, 40.9, 1.0),
    2: (29.05, 3.6, 34.84, 4.8, 24.91, 18.39),
    3: (34.1, 3.6, 30.67, 6.73, 5.59, 35.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.40404e-06, 4.52688e-11, 3.06922e-13, 2.8708e-16),
    5: (0.0, -2.69087e-07, 0.0, 0.0, 0.0),
    21: (-1.28368, 5.21342e-07, 2.92634e-09, -1.78291e-11, 3.32315e-14),
}  # fmt: skip


def rows(d11, d13, d21):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (61.836, 2.2, (1.804, 46.6)),  # 1
        (33.451, 10.0, None),
        (125.281, 3.5, (1.58313, 59.4)),
        (47.259, 11.55, None),
        (-69.97, 0.1, (1.61937, 19.2)),  # 5
        (-92.25, 5.0, (1.59282, 68.6)),
        (111.538, 8.3, None),
        (102.731, 7.67, (1.762, 40.1)),
        (-97.119, 0.15, None),
        (58.954, 3.0, (1.6968, 55.5)),  # 10
        (42.312, d11, None),
        (98.532, 3.01, (1.6968, 55.5)),
        (210.563, d13, None),
        (-644.972, 1.61, (1.84666, 23.8)),
        (-369.084, 5.1, None),  # 15
        (-56.889, 5.0, (1.738, 32.3)),
        (163.511, 0.3, None),
        (78.646, 5.15, (1.6968, 55.5)),
        (-111.89, 1.2, None),
        (-1913.358, 3.1, (1.6779, 54.9)),  # 20
        (-67.715, d21, None),
        (INF, 11.4, None),  # 22: stop
        (43.264, 4.35, (1.76182, 26.5)),
        (-42.628, 0.5, None),
        (-37.861, 3.8, (1.834, 37.2)),  # 25
        (28.124, 22.9, None),
        (-239.459, 10.88, (1.497, 81.5)),
        (-28.861, 1.6, None),
        (-37.186, 2.8, (1.8061, 33.3)),
        (-58.402, 0.5, None),  # 30
        (-1522.204, 7.01, (1.497, 81.5)),
        (-55.063, 0.15, None),
        (83.388, 2.2, (1.8, 29.8)),
        (37.583, 10.39, (1.59282, 68.6)),
        (1709.263, 6.2, None),  # 35
        (INF, 50.0, (1.51633, 64.1)),
        (INF, 0.0, None),
        (INF, 36.0, (1.6968, 55.5)),
        (INF, 1.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8970967B2/example-6")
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

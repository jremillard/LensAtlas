"""US8411368B2/example-8: zoom lens, 14 elements, 7.503 to 14.588 mm, f/4.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d9, d12, d18, d25
    1: (7.503, 4.05212, 58.175, 22.7797, 4.0409, 2.4721, 19.659123),
    2: (10.448, 4.05214, None, 10.9625, 4.2922, 5.2084, 20.443936),
    3: (14.588, 4.05235, None, 2.4, 4.2922, 9.0924, 21.392756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.56544e-05, 1.56679e-08, 1.10484e-10, -6.49881e-13, 1.43574e-15),
    10: (0.0, -1.0396e-06, -1.13322e-07, 4.24478e-08, 0.0, 0.0),
    19: (0.0, -6.89822e-05, -4.22724e-07, 6.04668e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d12, d18, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (35.5912, 2.0, (1.8042, 46.5)),  # 1
        (19.6, 6.2093, None),
        (46.5259, 2.0, (1.8047, 41)),
        (18.7138, 3.3754, None),
        (25.1217, 1.0, (1.8042, 46.5)),  # 5
        (18.0235, 7.2114, None),
        (-34.3639, 1.0, (1.497, 81.6)),
        (76.376, 2.0584, (1.84666, 23.8)),
        (551.5013, d9, None),
        (157.1576, 2.5599, (1.62628, 46.4)),  # 10
        (-6.9504, 0.7, (1.71758, 55.1)),
        (-24.7906, d12, None),
        (INF, 6.0, None),  # 13: stop
        (99.2001, 0.7, (1.84505, 24.2)),
        (20.8254, 6.7028, (1.55487, 64.3)),  # 15
        (-20.278, 0.2, None),
        (21.9882, 1.8134, (1.72799, 28.1)),
        (89.5592, d18, None),
        (-49.6105, 1.8835, (1.497, 81.6)),
        (-16.0908, 0.2, None),  # 20
        (-36.2552, 0.7, (1.497, 81.6)),
        (-50.0865, 1.0, (1.82611, 25.3)),
        (16.1832, 1.1523, None),
        (41.3055, 3.1368, (1.4889, 70.3)),
        (-21.0864, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8411368B2/example-8")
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

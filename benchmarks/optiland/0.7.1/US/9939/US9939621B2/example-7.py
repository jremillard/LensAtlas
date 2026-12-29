"""US9939621B2/example-7: zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d19
    1: (10.3, 3.56, 38.5, 19.255, 1.6, 3.777, 13.25317),
    2: (20.356, None, None, 6.343, 6.867, 7.568, 13.213846),
    3: (29.1, 5.66, 15.7, 2.342, 10.96, 10.723, 13.172665),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.815e-04, 4.949e-06, -2.802e-08, 0.0),
    4: (0.0, -2.152e-04, 4.869e-06, -9.757e-09, -2.834e-10),
    7: (0.0, -5.84e-05, -1.272e-06, 8.962e-08, -2.229e-09),
    16: (0.0, 2.682e-06, 4.729e-06, -1.432e-07, 1.899e-09),
    17: (0.0, 1.508e-04, 2.729e-06, -7.215e-08, 0.0),
    18: (0.0, 7.33e-05, 1.194e-06, -2.778e-08, 2.807e-11),
    19: (0.0, 7.834e-05, 1.005e-06, -1.24e-08, -1.054e-10),
}  # fmt: skip


def rows(d6, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (49.983, 0.8, (1.603, 65.44)),  # 1
        (9.505, 3.797, None),
        (105.0, 1.0, (1.623, 58.163)),
        (15.558, 0.1, None),
        (12.387, 2.3, (2.001, 25.455)),  # 5
        (17.35, d6, None),
        (17.524, 2.569, (1.623, 58.163)),
        (-10.281, 0.8, (1.603, 38.028)),
        (-57.158, 1.5, None),
        (INF, 2.772, None),  # 10: stop
        (18.079, 0.8, (1.583, 46.422)),
        (6.987, 3.0, (1.498, 82.57)),
        (-30.422, d13, None),
        (67.175, 0.8, (1.623, 58.163)),
        (11.2, d15, None),  # 15
        (-36.612, 2.616, (1.583, 59.46)),
        (-12.977, 0.3, None),
        (1000.0, 1.115, (1.583, 59.46)),
        (-210.703, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-7")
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

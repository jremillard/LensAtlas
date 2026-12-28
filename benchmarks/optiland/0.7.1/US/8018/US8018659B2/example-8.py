"""US8018659B2/example-8: zoom lens, 12 elements, 6.058 to 29.96 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d19, d21
    1: (6.05811, 3.6049, 36.7, 0.7033, 8.73335, 6.49635, 3.9481, 4.91546),
    2: (13.53447, 3.9258, 15.5, 5.73038, 3.70646, 5.53905, 4.12049, 5.69788),
    3: (29.96037, 5.9, 7.1, 8.03038, 1.40616, 1.20249, 12.65643, 1.5009),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3197, 1.0806e-05, 7.9986e-08, -9.7084e-10),
    11: (-0.2811, 1.6037e-04, -1.8892e-05, 8.0861e-07),
    12: (-1.0, -1e-04, 0.0, 0.0),
    15: (-0.5926, -2.0163e-04, 1.1143e-05, -2.2744e-07),
    16: (-0.761, 3.2549e-04, 8.9816e-06, -2.7426e-07),
    20: (-0.7014, -5.2357e-05, 8.5324e-06, -2.7757e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (65.8684, 1.0, (2.14352, 17.77)),  # 1
        (13.6116, 1.7, None),
        (INF, 9.8, (2.14352, 17.77)),
        (INF, 0.2, None),
        (38.9623, 2.2, (1.7432, 49.34)),  # 5
        (-24.3905, 0.15, None),
        (17.3836, 1.8, (1.8061, 40.92)),
        (-314.9651, d8, None),
        (-24.6323, 0.5, (1.816, 46.62)),
        (12.4982, 0.9, None),  # 10
        (-16.0731, 0.5, (1.73, 16.5)),
        (-6.8351, 0.6, (1.6935, 53.21)),
        (113.3352, d13, None),
        (INF, d14, None),  # 14: stop
        (6.1962, 2.5, (1.83481, 42.71)),  # 15
        (-18.9117, 0.15, None),
        (11.5005, 1.6, (1.6968, 55.53)),
        (-22.0689, 0.5, (2.00069, 25.46)),
        (4.3037, d19, None),
        (9.1414, 1.6, (1.5254, 56.25)),  # 20
        (28.3468, d21, None),
        (-231.7696, 0.6, (2.14352, 17.77)),
        (15.7331, 2.0, (1.51633, 64.14)),
        (-12.2434, 0.6, None),
        (INF, 0.8, (1.51633, 64.14)),  # 25
        (INF, 0.5005, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-8")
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

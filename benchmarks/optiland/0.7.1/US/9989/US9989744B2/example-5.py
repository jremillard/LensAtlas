"""US9989744B2/example-5: zoom lens, 16 elements, 10.3 to 97 mm, f/4.12 to 6.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d17, d23, d28
    1: (10.3, 4.12, 43.07103, 2.28937, 13.12572, 6.29895, 2.43367, 6.60623, 13.448981),
    2: (50.00001, 5.81, None, 28.97477, 3.71901, 3.32684, 5.40578, 3.3, 30.805751),
    3: (96.99995, 6.48, None, 38.62002, 2.0, 1.4, 7.33262, 3.3, 31.84525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (-21.0, 1.61374e-05, -2.79859e-08, -1.22068e-09, 0.0),
    24: (2.6281, -1.21377e-04, -7.10924e-07, 1.36403e-08, -4.10781e-10),
}  # fmt: skip


def rows(d5, d13, d14, d17, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (251.8446, 1.6, (1.95, 29.37)),  # 1
        (36.8495, 7.9, (1.49782, 82.57)),
        (-162.8867, 0.1, None),
        (41.6898, 5.75, (1.883, 40.66)),
        (7827.271, d5, None),  # 5
        (-808.8261, 1.0, (1.883, 40.66)),
        (9.5148, 3.6, None),
        (-15.5435, 1.0, (1.883, 40.66)),
        (143.0303, 0.1, None),
        (28.6318, 3.05, (1.80809, 22.74)),  # 10
        (-13.3111, 0.25, None),
        (-12.1771, 1.0, (1.83481, 42.73)),
        (-36.4394, d13, None),
        (INF, d14, None),  # 14: stop
        (27.0772, 1.0, (2.00069, 25.46)),  # 15
        (15.7705, 2.5, (1.744, 44.8)),
        (-35.2142, d17, None),
        (12.6941, 2.95, (1.49782, 82.57)),
        (-24.8876, 1.0, (1.84666, 23.8)),
        (775.1758, 2.15, None),  # 20
        (-227.655, 1.0, (1.8061, 40.97)),
        (8.8217, 2.2, (1.84666, 23.8)),
        (19.584, d23, None),
        (15.0, 3.15, (1.58313, 59.42)),
        (-23.9888, 0.1, None),  # 25
        (-509.6518, 4.2, (1.58144, 40.98)),
        (-7.8594, 1.0, (1.954, 33.46)),
        (-200.0, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9989744B2/example-5")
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

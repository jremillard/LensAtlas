"""US9709779B2/example-3: zoom lens, 19 elements, 10.3 to 97 mm, f/4.11 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d17, d33
    1: (10.3, 4.11, 40.21026, 2.1, 18.62936, 3.5519, 3.19885, 14.049277),
    2: (50.00015, 5.79, None, 28.21026, 3.83407, 3.36681, 3.38394, 35.471915),
    3: (97.00042, 5.82, None, 39.06515, 2.0, 1.6, 5.15075, 36.13074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (19.0, 9.82146e-05, -6.04337e-07, 2.59138e-09, 1.16839e-11),
    21: (19.0, 1.53849e-05, 1.73734e-07, -2.83188e-09, 0.0),
    33: (1.9454, -6.43442e-05, -1.32869e-06, 1.61809e-08, -4.99485e-10),
}  # fmt: skip


def rows(d5, d13, d14, d17, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (100.6708, 1.6, (2.0033, 28.27)),  # 1
        (38.2945, 7.45, (1.49782, 82.57)),
        (-587.4003, 0.1, None),
        (40.2838, 5.45, (1.83481, 42.73)),
        (280.5337, d5, None),  # 5
        (202.2993, 1.0, (1.85135, 40.1)),
        (7.9721, 5.15, None),
        (-9.9586, 1.0, (1.883, 40.66)),
        (-44.8957, 0.1, None),
        (74.4947, 3.15, (1.80809, 22.74)),  # 10
        (-13.5735, 0.65, None),
        (-10.3252, 1.0, (1.883, 40.66)),
        (-14.1555, d13, None),
        (INF, d14, None),  # 14: stop
        (26.4355, 1.0, (1.954, 33.46)),  # 15
        (14.5535, 2.95, (1.7, 48.11)),
        (-46.9949, d17, None),
        (13.6121, 3.5, (1.49782, 82.57)),
        (-26.0652, 1.0, (2.00069, 25.46)),
        (-274.8099, 2.15, None),  # 20
        (1292.9454, 1.0, (1.8061, 40.71)),
        (10.6698, 2.15, (1.80809, 22.74)),
        (23.0448, 2.8, None),
        (19.2818, 3.45, (1.54814, 45.51)),
        (-13.8291, 0.1, None),  # 25
        (-32.9399, 2.85, (1.62004, 36.4)),
        (-8.0721, 1.0, (1.954, 33.46)),
        (-206.7578, 0.1, None),
        (18.558, 1.0, (2.00069, 25.46)),
        (7.4367, 4.2, (1.64769, 33.73)),  # 30
        (-21.5339, 1.75, None),
        (-9.9511, 1.0, (1.7433, 49.32)),
        (-17.6298, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9709779B2/example-3")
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

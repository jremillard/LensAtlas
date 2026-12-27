"""US10338361B2/example-4: zoom lens, 16 elements, 8.382 to 17.614 mm, f/2.93 to 4.05. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d18, d21, d26, d28
    1: (8.3823, 2.93252, 52.5951, 21.2511, 1.5, 7.9817, 1.1732, 14.194836),
    2: (11.6241, 3.64247, None, 9.9072, 3.9101, 5.5755, 3.9661, 14.239879),
    3: (17.6145, 4.04959, None, 0.883, 7.0522, 2.431, 10.8213, 14.371571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.96056, 9.31763e-05, -9.55483e-07, 6.19211e-09, -2.50016e-11, 4.27081e-14),
    4: (-0.56431, -9.01357e-06, -1.29278e-06, 5.16435e-09, -2.42864e-11, 0.0),
    10: (0.0, -6.71562e-05, -1.32428e-07, -8.19736e-11, 0.0, 0.0),
    22: (0.0, -5.0416e-05, -5.48566e-08, -6.62282e-11, 0.0, 0.0),
    27: (0.0, 9.09316e-06, 2.10645e-07, -2.2046e-09, 0.0, 0.0),
    28: (0.0, 1.95692e-05, 2.05369e-07, -2.72082e-09, 1.26295e-12, 0.0),
}  # fmt: skip


def rows(d9, d18, d21, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (41.2308, 1.2, (1.81465, 42.1)),  # 1
        (16.71, 3.4428, None),
        (15.5119, 1.5, (1.73714, 53.6)),
        (9.0222, 8.8197, None),
        (-89.4571, 0.7, (1.437, 95.1)),  # 5
        (16.2061, 1.9706, None),
        (18.3802, 6.9846, (1.8398, 34.5)),
        (73.0746, 0.7, (1.61572, 60.6)),
        (33.8186, d9, None),
        (227.9903, 4.7936, (1.70229, 47.6)),  # 10
        (-25.0771, 0.8876, None),
        (INF, 3.3399, None),  # 12: stop
        (-43.855, 2.2497, (1.83948, 21.3)),
        (-9.7346, 0.5, (1.99985, 29.1)),
        (16.8239, 2.8412, (1.68256, 49.9)),  # 15
        (-18.8636, 0.3, None),
        (28.7635, 3.2234, (1.497, 81.5)),
        (-15.2016, d18, None),
        (-2735.9157, 2.7091, (1.94607, 18)),
        (-13.0309, 0.7, (1.91026, 23.8)),  # 20
        (25.0561, d21, None),
        (23.8003, 3.6232, (1.55352, 64.4)),
        (-23.8202, 0.7234, None),
        (-122.9191, 0.5, (1.85513, 29.2)),
        (12.077, 2.6237, (1.60232, 61.3)),  # 25
        (26.0, d26, None),
        (36.3654, 2.3173, (1.82115, 24.1)),
        (667.8754, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338361B2/example-4")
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

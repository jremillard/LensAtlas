"""US10473901B2/example-7: zoom lens, 20 elements, 24.77 to 67.86 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d17, d28, d35, d38
    1: (24.77, 2.9, 42.4, 49.068, 3.346, 19.428, 1.5, 39.982),
    2: (47.5, 2.9, None, 12.647, 19.816, 10.413, 10.465, 39.983),
    3: (67.86, 2.9, None, 1.8, 33.635, 3.291, 17.538, 40.044),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.9547, 5.69885e-06, -1.82979e-09, 8.49633e-13),
    3: (-15.0, -6.77491e-07, -2.49807e-10, 0.0),
    25: (-20.0, 3.06942e-07, -6.70956e-10, 0.0),
    29: (4.8695, -6.89526e-07, 2.25877e-09, 0.0),
}  # fmt: skip


def rows(d7, d17, d28, d35, d38):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (155.89691, 2.9, (1.74389, 49.5)),  # 1
        (29.88191, 12.307, None),
        (-998.95016, 0.38, (1.56093, 36.6)),
        (-380.0, 2.1, (1.755, 52.3)),
        (54.41504, 0.2, None),  # 5
        (48.25639, 5.777, (1.902, 25.3)),
        (111.71017, d7, None),
        (75.52522, 4.5, (1.75, 53)),
        (599.23665, 3.427, None),
        (65.44832, 4.5, (1.755, 52.3)),  # 10
        (-536.13486, 0.864, None),
        (-161.64034, 1.55, (1.902, 25.3)),
        (48.6, 1.455, None),
        (77.92408, 4.65, (1.7725, 49.6)),
        (-199.82321, 7.785, None),  # 15
        (59.54554, 5.676, (1.816, 46.6)),
        (-305.53264, d17, None),
        (INF, 2.0, None),  # 18: stop
        (-140.0, 1.2, (1.7725, 49.6)),
        (34.07853, 4.022, None),  # 20
        (-34.0, 1.2, (1.72916, 54.6)),
        (-47.36695, 0.1, None),
        (60.05931, 3.182, (1.84666, 23.8)),
        (-160.47286, 0.999, None),
        (-266.9018, 1.1, (1.7725, 49.6)),  # 25
        (80.68524, 0.78, None),
        (68.16544, 1.736, (1.84666, 23.8)),
        (100.0, d28, None),
        (300.52804, 4.082, (1.55332, 71.7)),
        (-61.39111, 0.1, None),  # 30
        (178.1499, 4.513, (1.603, 65.4)),
        (-65.35343, 0.2, None),
        (142.59265, 7.934, (1.6516, 58.6)),
        (-28.88978, 1.4, (1.902, 29.1)),
        (300.0, d35, None),  # 35
        (137.0316, 1.4, (1.83, 37)),
        (64.66324, 3.65, (1.59319, 67.9)),
        (735.0, d38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10473901B2/example-7")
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

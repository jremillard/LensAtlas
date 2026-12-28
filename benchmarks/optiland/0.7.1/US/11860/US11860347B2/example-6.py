"""US11860347B2/example-6: zoom lens, 29 elements, 20 to 69.95 mm, f/2.8 to 2.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d16, d18, d27, d30
    1: (20.0, 2.8, 36.5, 0.2, 0.39, 53.0, 9.4),
    2: (33.17, 2.8, 24.05, 10.21, 13.83, 27.61, 11.35),
    3: (47.04, 2.8, 17.47, 15.89, 21.46, 15.35, 10.29),
    4: (59.71, 2.8, 13.92, 19.27, 26.0, 9.99, 7.73),
    5: (69.95, 2.94, 11.95, 21.28, 28.7, 8.0, 5.01),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    8: (1.29407, 2.31557e-07, -2.68991e-11, -2.81353e-14, 7.51929e-17, -1.34264e-19, 8.67842e-23, -1.59245e-26),
    19: (1.88395, -2.59795e-07, -1.00817e-10, -3.87431e-11, 3.92036e-13, -2.61941e-15, 8.97129e-18, -1.2133e-20),
}  # fmt: skip


def rows(d16, d18, d27, d30):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (259.203, 3.2, (1.7725, 49.6)),  # 1
        (46.183, 17.31, None),
        (-125.889, 2.7, (1.76385, 48.5)),
        (122.608, 0.2, None),
        (92.639, 4.65, (1.92286, 20.9)),  # 5
        (206.629, 5.42, None),
        (-740.154, 5.02, (1.62041, 60.3)),
        (-157.499, 8.68, None),
        (-23818.551, 10.66, (1.497, 81.5)),
        (-58.538, 2.5, (1.7888, 28.4)),  # 10
        (-99.639, 0.2, None),
        (113.508, 2.5, (1.738, 32.3)),
        (60.437, 16.88, (1.497, 81.5)),
        (-92.951, 6.0, None),
        (114.537, 3.81, (1.53775, 74.7)),  # 15
        (239.811, d16, None),
        (104.114, 5.52, (1.76385, 48.5)),
        (-553.864, d18, None),
        (56.194, 1.2, (1.883, 40.8)),
        (21.027, 6.89, None),  # 20
        (-52.667, 3.16, (1.84666, 23.8)),
        (-27.535, 0.7, (1.7725, 49.6)),
        (-53.152, 2.02, None),
        (-28.45, 0.7, (1.72916, 54.7)),
        (-2270.665, 0.16, None),  # 25
        (69.298, 4.0, (1.65412, 39.7)),
        (-69.049, d27, None),
        (-38.178, 0.9, (1.6516, 58.5)),
        (-293.232, 2.18, (1.8081, 22.8)),
        (-129.854, d30, None),  # 30
        (INF, 1.3, None),  # 31: stop
        (197.392, 4.57, (1.883, 40.8)),
        (-68.628, 0.2, None),
        (-2479.117, 2.45, (1.603, 65.4)),
        (-149.668, 0.2, None),  # 35
        (793.209, 3.77, (1.497, 81.5)),
        (-72.013, 1.2, (2.001, 29.1)),
        (-678.065, 0.2, None),
        (61.617, 8.61, (1.69895, 30.1)),
        (-46.25, 1.1, (2.001, 29.1)),  # 40
        (181.075, 38.0, None),
        (79.448, 6.31, (1.6935, 50.8)),
        (-73.361, 5.0, None),
        (39.471, 7.91, (1.43875, 94.9)),
        (-47.213, 1.0, (2.00069, 25.5)),  # 45
        (43.158, 3.79, None),
        (89.391, 5.23, (1.8081, 22.8)),
        (-66.694, 1.0, (1.883, 40.8)),
        (-382.681, 0.2, None),
        (21.802, 2.37, (1.43875, 94.7)),  # 50
        (21.427, 48.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11860347B2/example-6")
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

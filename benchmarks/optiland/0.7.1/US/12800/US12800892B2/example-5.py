"""US12800892B2/example-5: zoom lens, 16 elements, 16.48 to 27.17 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d9, d11, d13, d19, d29
    1: (16.48, 2.88, 47.52, 24.37, 4.89, 4.91, 7.96, 16.21),
    2: (20.0, 2.88, 43.53, 13.82, 5.8, 4.0, 7.6, 19.66),
    3: (27.17, 2.88, 37.44, 1.32, 7.29, 2.51, 6.03, 27.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.18963e-05, 1.98677e-08, -2.70116e-10, 8.62807e-13, -1.49474e-15),
    28: (0.0, -1.07322e-04, 5.6409e-07, -5.66215e-09, 4.0503e-11, -9.87271e-14),
    29: (0.0, -6.27071e-05, 4.21985e-07, -2.67643e-09, 1.64691e-11, -3.83373e-14),
}  # fmt: skip


def rows(d9, d11, d13, d19, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (74.64, 1.4, (1.95375, 32.3)),  # 1
        (23.024, 0.05, (1.53344, 52.7)),
        (20.291, 7.18, None),
        (78.77, 1.2, (1.48749, 70.2)),
        (22.698, 8.88, None),  # 5
        (-42.275, 1.1, (1.497, 81.7)),
        (65.581, 0.28, None),
        (44.155, 5.88, (1.90043, 37.4)),
        (-77.8, d9, None),
        (59.947, 2.04, (1.7725, 49.6)),  # 10
        (-497.873, d11, None),
        (-27.717, 0.85, (1.804, 46.5)),
        (-816.567, d13, None),
        (INF, 0.61, None),  # 14: stop
        (54.261, 5.36, (1.497, 81.7)),  # 15
        (-26.826, 0.15, None),
        (35.997, 7.28, (1.497, 81.7)),
        (-20.476, 0.95, (1.83481, 42.7)),
        (-62.913, d19, None),
        (-81.113, 1.9, (1.90366, 31.3)),  # 20
        (-34.112, 0.9, (1.6134, 44.3)),
        (151.041, 2.98, None),
        (27.944, 7.98, (1.497, 81.7)),
        (-27.944, 0.25, None),
        (-74.984, 6.77, (1.53775, 74.7)),  # 25
        (-15.36, 1.0, (1.8707, 40.7)),
        (729.466, 1.42, None),
        (-161.561, 1.7, (1.58283, 59.5)),
        (769.541, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12800892B2/example-5")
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

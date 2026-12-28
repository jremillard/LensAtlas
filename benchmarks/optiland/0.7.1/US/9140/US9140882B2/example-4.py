"""US9140882B2/example-4: zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d24, d27, d31
    1: (4.04999, 2.91874, None, 0.89998, 35.76116, 6.03285, 4.83196, 0.529848),
    2: (10.79998, 3.71182, 20.77681, 15.68434, 15.85696, 7.04324, 11.32534, 0.529743),
    3: (27.00005, 4.50821, 8.53606, 33.4857, 7.7692, 5.57862, 19.98638, 0.52958),
    4: (68.80017, 5.00673, 3.38074, 49.02588, 3.30159, 5.57862, 24.48645, 0.529403),
    5: (176.29984, 6.10493, 1.29845, 57.66328, 1.85, 31.56489, 3.00019, 0.528784),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.664, 7.9545e-05, -7.84311e-07, 0.0),
    17: (0.0, 9.09695e-05, -2.2174e-06, 0.0),
    21: (-1.2251, -7.86911e-06, 3.34589e-06, -3.52335e-08),
    22: (-1.5292, 2.74626e-05, 5.56682e-06, 0.0),
}  # fmt: skip


def rows(d7, d14, d24, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (285.0493, 1.8, (1.910822, 35.25)),  # 1
        (71.654, 5.4, (1.49782, 82.57)),
        (-297.4587, 0.2, None),
        (71.6702, 3.1, (1.59319, 67.9)),
        (377.891, 0.1, None),  # 5
        (46.5321, 3.4, (1.49782, 82.57)),
        (144.66, d7, None),
        (126.0732, 1.1, (1.883, 40.66)),
        (7.7618, 4.62, None),
        (-26.4844, 0.9, (1.7725, 49.62)),  # 10
        (30.7368, 0.2, None),
        (16.3094, 4.3, (1.80518, 25.45)),
        (-13.4488, 1.0, (1.883, 40.66)),
        (317.7485, d14, None),
        (INF, 0.75, None),  # 15: stop
        (8.3605, 2.5, (1.592014, 67.02)),
        (-184.1125, 0.2, None),
        (12.3627, 2.3, (1.49782, 82.57)),
        (-68.766, 0.9, (1.834, 37.18)),
        (7.7043, 1.8, None),  # 20
        (14.6432, 1.9, (1.6935, 53.2)),
        (-14.0058, 0.8, None),
        (-16.2578, 0.8, (1.83481, 42.73)),
        (56.4077, d24, None),
        (17.2087, 2.0, (1.48749, 70.32)),  # 25
        (-40.3417, 0.8, (1.801, 34.92)),
        (-194.9438, d27, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.39, None),
        (INF, 0.5, (1.5168, 63.88)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9140882B2/example-4")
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

"""US7835089B2/example-3: zoom lens, 12 elements, 5.152 to 24.236 mm, f/4.12 to 6.04. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d17, d20, d23, d27
    1: (5.15199, 4.11749, 40.18289, 0.5, 9.08002, 8.82371, 1.0, 6.11626, 0.599662),
    2: (10.14959, 4.50702, None, 5.23786, 4.34217, 5.68099, 2.18397, 8.07499, 0.599213),
    3: (24.2364, 6.03932, None, 8.98004, 0.59999, 1.0, 2.55813, 12.38184, 0.597914),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.8478e-05, -3.9707e-07, 2.6125e-09),
    6: (0.0, 2.8424e-05, -1.6747e-07, 2.8003e-09),
    8: (0.0, -4.7218e-04, -1.4168e-06, -1.8345e-07),
    14: (0.0, 7.1602e-05, -2.5089e-07, 0.0),
    18: (3.2637, -2.7225e-04, 1.5896e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d17, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (27.2773, 0.7, (1.92286, 20.88)),  # 1
        (8.9548, 2.68, None),
        (INF, 8.4, (1.84666, 23.78)),
        (INF, 0.2, None),
        (13.6668, 2.55, (1.6935, 53.22)),  # 5
        (-17.227, d6, None),
        (-32.5, 0.7, (1.755121, 45.6)),
        (6.2845, 0.97, None),
        (-17.7842, 0.4, (1.882997, 40.76)),
        (7.5992, 1.8, (1.92286, 20.88)),  # 10
        (-52.9614, d11, None),
        (INF, 0.3, None),  # 12: stop
        (8.7381, 1.3, (1.6935, 53.22)),
        (-29.8645, 0.1, None),
        (7.2172, 1.55, (1.518229, 58.93)),  # 15
        (-12.4753, 0.4, (1.882997, 40.76)),
        (7.9213, d17, None),
        (14.2955, 3.45, (1.6935, 53.22)),
        (-5.5249, 0.65, (1.903658, 31.31)),
        (-10.9042, d20, None),  # 20
        (17.7272, 2.6, (1.603001, 65.44)),
        (-7.1407, 0.4, (1.834, 37.16)),
        (16.1148, d23, None),
        (INF, 0.21, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7835089B2/example-3")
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

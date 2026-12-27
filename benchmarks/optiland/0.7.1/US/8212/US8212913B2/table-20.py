"""US8212913B2/table-20: zoom lens, 12 elements, 4.753 to 83.986 mm, f/2.92 to 5.04. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7529, 2.915, 38.5682, 0.6, 28.9912, 6.713, 5.378, 0.878778),
    2: (33.0026, 3.35985, None, 24.454, 3.3558, 4.7082, 11.7933, 0.870545),
    3: (83.9855, 5.03984, None, 29.7149, 2.1, 24.3615, 3.0057, 0.870892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.66508e-04, -1.15597e-05, 1.7962e-07, -1.39984e-09),
    9: (0.0, 2.47623e-04, -1.22743e-05, 2.02317e-07, -1.26666e-09),
    16: (0.0, -2.97915e-04, -1.99424e-06, -3.72882e-07, 8.76757e-09),
    19: (0.0, -2.54151e-05, 1.15768e-06, -1.5969e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (47.6246, 0.3, (1.84666, 23.8)),  # 1
        (31.2526, 4.3216, (1.497, 81.6)),
        (4446.75167, 0.15, None),
        (27.48777, 2.72, (1.73593, 51.6)),
        (60.21619, d5, None),  # 5
        (28.96503, 0.7, (2.0006, 25.5)),
        (7.24362, 4.317, None),
        (-19.98426, 0.3, (1.71386, 54.5)),
        (22.37765, 0.9366, None),
        (17.6008, 2.0576, (1.92286, 20.9)),  # 10
        (-28.82319, 0.3, (1.77494, 44.9)),
        (130.3043, d12, None),
        (INF, 1.2, None),  # 13: stop
        (8.76142, 1.2628, (1.69188, 52.1)),
        (163.49317, 2.6496, None),  # 15
        (10.57314, 1.7636, (1.66903, 56.9)),
        (-8.70263, 0.4644, (1.72619, 32.7)),
        (6.8785, d18, None),
        (13.99649, 3.4247, (1.59108, 61.9)),
        (-14.99712, 0.3, (1.847, 23.8)),  # 20
        (-31.04929, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-20")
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

"""US9274324B2/embodiment-1: zoom lens, 11 elements, 4.87 to 18.505 mm, f/1.44 to 2.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d18, d20, d22
    1: (4.8701, 1.4419, 42.7088, 0.5, 27.7559, 2.2969, 1.5, 2.632537),
    2: (9.4812, 1.83212, None, 8.9454, 10.3818, 7.0241, 2.1043, 2.643011),
    3: (18.5051, 2.50051, None, 18.2293, 1.0006, 15.9677, 2.3765, 2.631652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.60161e-05, 1.35741e-07, -1.01182e-09, 2.89791e-12),
    4: (0.0, -5.90365e-05, -4.14701e-07, 4.2854e-09, -7.68639e-11),
    9: (0.0926923, -1.7014e-05, 9.77899e-07, -2.27301e-08, 6.05659e-10),
    10: (0.0, 7.12689e-05, 1.10909e-06, -1.92216e-08, 7.96891e-10),
    18: (0.0, 3.55157e-05, 7.63891e-07, -3.54067e-08, 8.48322e-10),
    20: (0.0, -1.05553e-04, 7.26019e-06, -2.35521e-07, 3.25007e-09),
    21: (0.0, -3.32833e-04, 1.87418e-05, -5.98809e-07, 9.07556e-09),
}  # fmt: skip


def rows(d2, d8, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (52.201, 3.142, (1.48749, 70.4)),  # 1
        (-228.852, d2, None),
        (237.631, 0.75, (1.88202, 37.2)),
        (10.924, 5.586, None),
        (-24.527, 0.951, (1.48842, 81.7)),  # 5
        (35.11, 1.4, None),
        (33.216, 2.5, (2.00272, 19.3)),
        (930.312, d8, None),
        (12.554, 3.5, (1.86836, 41.6)),
        (247.24, 1.272, None),  # 10
        (11.292, 2.058, (1.72769, 53.6)),
        (271.358, 0.5, (1.8156, 22.6)),
        (7.591, 2.679, None),
        (INF, 2.221, None),  # 14: stop
        (351.358, 1.0, (1.66688, 29.7)),  # 15
        (17.59, 0.75, None),
        (15.111, 2.5, (1.725, 54)),
        (-38.415, d18, None),
        (11.34, 3.0, (1.69548, 55.9)),
        (30.138, d20, None),  # 20
        (15.886, 0.75, (1.88938, 37.9)),
        (13.587, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274324B2/embodiment-1")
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

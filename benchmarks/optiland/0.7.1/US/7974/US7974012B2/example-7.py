"""US7974012B2/example-7: zoom lens, 18 elements, 18.4 to 102.5 mm, f/3.7 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d27, d32
    1: (18.4, 3.7, 38.7, 1.805, 17.359, 2.4, 3.997, 38.850146),
    2: (55.0, 5.2, None, 23.781, 4.967, 4.774, 1.547, 61.185194),
    3: (102.5, 5.9, None, 35.291, 0.2, 5.3, 1.0, 73.84854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (9.4276, 1.4436e-05, -8.2156e-08, 1.8205e-10, -2.5845e-13),
    21: (-3.4536, 1.6708e-05, -8.0876e-09, 0.0, 0.0),
    32: (686.4144, 1.2806e-05, -2.808e-08, 2.4899e-11, -1.0361e-12),
}  # fmt: skip


def rows(d5, d14, d20, d27, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (124.9637, 1.8, (1.84666, 23.78)),  # 1
        (56.883, 7.1441, (1.612832, 63.88)),
        (-7734.1185, 0.1, None),
        (49.2404, 4.415, (1.753624, 49.99)),
        (144.3285, d5, None),  # 5
        (82.4998, 0.2, (1.55389, 38.09)),
        (67.3309, 1.0, (1.765402, 50.68)),
        (11.5199, 6.3636, None),
        (-27.5207, 1.0, (1.832009, 37.22)),
        (33.8876, 0.7433, None),  # 10
        (28.4691, 5.4311, (1.848138, 23.01)),
        (-26.0659, 0.8224, None),
        (-22.5881, 1.0028, (1.831988, 37.28)),
        (-100.4879, d14, None),
        (INF, 1.1, None),  # 15: stop
        (23.7667, 1.75, (1.84666, 23.78)),
        (14.2775, 4.0262, (1.519, 53.27)),
        (-84.0994, 0.2, None),
        (25.296, 2.6614, (1.507189, 80.31)),
        (-199.9118, d20, None),  # 20
        (-48.1707, 0.15, (1.55389, 38.09)),
        (-50.0223, 1.0, (1.834, 37.16)),
        (19.0552, 0.72, None),
        (21.6558, 2.8272, (1.805181, 25.43)),
        (-1722.7441, 4.8673, None),  # 25
        (-20.2262, 1.0, (1.729242, 54.65)),
        (-31.0886, d27, None),
        (37.4227, 5.5104, (1.494951, 66.05)),
        (-21.3225, 0.2115, None),
        (32.6832, 7.1815, (1.48749, 70.41)),  # 30
        (-15.2216, 1.4, (1.8061, 40.78)),
        (429.234, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7974012B2/example-7")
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

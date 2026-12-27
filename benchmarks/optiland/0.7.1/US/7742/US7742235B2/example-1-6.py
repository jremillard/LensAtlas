"""US7742235B2/example-1-6: zoom lens, 6 elements, 4.747 to 16.532 mm, f/2.89 to 5.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.7475, 2.8868, 38.1898, 14.5443, 2.7844, 4.3767),
    2: (8.7879, 3.81013, None, 5.789, 7.9014, 4.051),
    3: (16.5318, 5.71191, None, 1.356, 17.5048, 2.4969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.52569, 9.91831e-04, -3.80305e-05, 1.55672e-06, -1.00099e-08, -8.10532e-10, 1.45996e-11),
    3: (0.0, 1.02754e-04, -2.39064e-05, 1.06717e-06, -1.34725e-08, -3.79007e-10, 8.99162e-12),
    6: (-0.216738, -3.6508e-04, 3.15745e-05, -9.36779e-06, 1.02727e-06, 0.0, 0.0),
    11: (0.0, 8.92736e-05, 1.25593e-05, -5.70164e-07, 0.0, 0.0, 0.0),
    12: (0.0, 4.23038e-04, -3.06887e-05, 4.747e-06, -3.25614e-07, 7.45183e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (32.69591, 1.0, (1.9, 34.5)),  # 1
        (5.31144, 1.6766, None),
        (8.20655, 1.6, (2.14001, 17)),
        (12.92607, d4, None),
        (INF, 0.35, None),  # 5: stop
        (4.63241, 2.5, (1.80359, 40.8)),
        (-16.75005, 0.4, (1.80518, 25.5)),
        (4.08986, 0.4769, None),
        (16.2649, 1.1441, (1.7725, 49.6)),
        (-16.2649, d10, None),  # 10
        (34.991, 1.52, (1.66547, 55.2)),
        (-19.75175, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, 0.8874, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7742235B2/example-1-6")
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

"""US12282143B2/example-11: zoom lens, 16 elements, 18.54 to 116.804 mm, f/4.09 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d24
    1: (18.54, 4.09, 40.4, 1.01, 31.025, 1.04, 21.801),
    2: (116.804, 4.12, None, 31.031, 1.004, 12.533, 10.308),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    8: (0.0, 6.365428e-05, 0.0, -1.6520578e-06, 0.0, 3.6308297e-08, 0.0, -6.2436489e-10, 0.0, 7.5884189e-12, 0.0, -6.0903631e-14, 0.0, 3.0342366e-16, 0.0, -8.4569318e-19, 0.0, 1.0050279e-21),
    9: (0.0, 5.81157e-05, 0.0, -8.670271e-07, 0.0, -4.5783717e-08, 0.0, 3.8246956e-09, 0.0, -1.3330761e-10, 0.0, 2.608278e-12, 0.0, -2.9426472e-14, 0.0, 1.785637e-16, 0.0, -4.5150703e-19),
    17: (0.0, -3.8865422e-05, 7.6564967e-05, -7.1121281e-05, 3.1399739e-05, -7.0470848e-06, 5.5583077e-07, 9.7347054e-08, -2.8941874e-08, 2.6732043e-09, -2.382375e-11, -1.4334971e-11, 1.0709284e-12, -2.530802e-14, 0.0, 0.0, 0.0, 0.0),
    18: (0.0, 7.1075371e-05, -2.324554e-05, 8.8240861e-06, -1.6886838e-06, 1.8063804e-07, -1.8197456e-08, 2.8022294e-09, -6.9908347e-11, -6.656184e-11, 9.3073733e-12, -2.8836404e-13, -1.8458979e-14, 1.0024286e-15, 0.0, 0.0, 0.0, 0.0),
    25: (0.0, -3.3313022e-07, 0.0, -3.1035733e-07, 0.0, 1.3953513e-08, 0.0, -1.909162e-10, 0.0, -7.6081743e-13, 0.0, 5.1744107e-14, 0.0, -5.9555663e-16, 0.0, 2.9430982e-18, 0.0, -5.4890319e-21),
    26: (0.0, 1.5864674e-05, 0.0, 4.6814967e-07, 0.0, -2.8075495e-08, 0.0, 9.8406524e-10, 0.0, -1.9031014e-11, 0.0, 2.1392501e-13, 0.0, -1.3822383e-15, 0.0, 4.7328661e-18, 0.0, -6.6078617e-21),
}  # fmt: skip


def rows(d7, d15, d21, d24):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (192.92207, 1.7, (1.85, 27.03)),  # 1
        (55.87757, 8.275, (1.53775, 74.7)),
        (-19857.12051, 0.12, None),
        (97.4892, 3.513, (1.59282, 68.63)),
        (357.36706, 0.119, None),  # 5
        (45.91557, 5.212, (1.79828, 48.27)),
        (158.1434, d7, None),
        (220.9427, 1.2, (1.8061, 40.73)),
        (12.90803, 6.338, None),
        (-27.04466, 0.649, (1.77535, 50.3)),  # 10
        (49.1182, 0.119, None),
        (31.02315, 4.317, (1.84667, 23.79)),
        (-31.02315, 0.634, None),
        (-22.65111, 0.6, (1.883, 40.85)),
        (-83.32898, d15, None),  # 15
        (INF, 1.2, None),  # 16: stop
        (18.20448, 4.489, (1.48789, 83.67)),
        (-47.7735, 1.366, None),
        (29.9722, 0.801, (1.91097, 36.5)),
        (13.00001, 6.824, (1.53775, 74.7)),  # 20
        (-23.7988, d21, None),
        (-75.50247, 2.015, (1.89502, 25.23)),
        (-18.7696, 0.61, (1.76963, 51.04)),
        (23.68241, d24, None),
        (-178.41215, 5.155, (1.58313, 59.46)),  # 25
        (-16.62193, 0.12, None),
        (-20.45076, 0.81, (2.00272, 19.32)),
        (-52.28769, 4.475, None),
        (-199.21751, 6.124, (1.72073, 29.78)),
        (-43.15335, 19.776, None),  # 30
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.019, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-11")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

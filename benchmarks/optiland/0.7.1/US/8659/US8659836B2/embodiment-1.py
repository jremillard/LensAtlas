"""US8659836B2/embodiment-1: zoom lens, 10 elements, 14.49 to 40.529 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d20
    1: (14.49, 3.64059, 41.0405, 17.603, 1.7543, 5.6723, 14.198763),
    2: (24.234, 5.61615, None, 6.8798, 6.2591, 6.3139, 14.1983),
    3: (40.5295, 5.82464, None, 0.6, 13.2454, 8.0834, 14.197043),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.1433e-04, -2.73642e-06, -1.81751e-07, 8.35162e-09, -1.42478e-10, 8.84996e-13),
    4: (0.0, 3.22844e-05, -1.66729e-06, -2.57482e-07, 1.10947e-08, -1.8805e-10, 1.18679e-12),
    7: (0.0, -5.69498e-05, 2.13494e-06, -9.94478e-08, 1.3831e-09, 0.0, 0.0),
    8: (0.0, 4.69992e-05, 1.60144e-06, -8.851e-08, 1.33183e-09, 0.0, 0.0),
    15: (0.0, 1e-04, -2.38593e-08, -2.79111e-07, 8.03822e-09, 0.0, 0.0),
    16: (0.0, 1.17667e-04, 1.24041e-06, -3.69879e-07, 9.11802e-09, 0.0, 0.0),
    17: (0.0, 2.70193e-05, 3.42308e-06, -3.03103e-08, 1.38982e-10, -1.18135e-11, 1.29681e-13),
    18: (0.0, -4.85731e-06, 3.42655e-06, -7.08312e-08, 1.51182e-09, -2.61077e-11, 1.65571e-13),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (16.5683, 0.65, (1.91082, 35.2)),  # 1
        (8.5231, 5.2498, None),
        (-16.6766, 0.4, (1.5825, 59.4)),
        (-1000.0, 0.2, None),
        (34.396, 1.2993, (1.94595, 18)),  # 5
        (260.7164, d6, None),
        (11.9461, 2.2378, (1.772, 50)),
        (-77.5774, 1.0, None),
        (INF, 2.1816, None),  # 9: stop
        (80.104, 0.6395, (1.8061, 33.3)),  # 10
        (7.0344, 2.7874, (1.497, 81.6)),
        (-22.5208, 1.2, None),
        (38.9175, 1.2082, (1.53172, 48.8)),
        (-129.7685, d14, None),
        (-2520.0317, 0.5, (1.854, 40.4)),  # 15
        (13.3607, d16, None),
        (-35.5134, 1.1912, (1.54, 56)),
        (-32.3159, 0.2, None),
        (27.4396, 2.8953, (1.7495, 35)),
        (-1000.0, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8659836B2/embodiment-1")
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

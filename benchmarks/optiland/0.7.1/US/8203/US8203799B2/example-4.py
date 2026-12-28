"""US8203799B2/example-4: zoom lens, 8 elements, 5 to 15 mm, f/2.9 to 5.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.99999, 2.9, 41.1, 6.68883, 0.70196, 5.43069),
    2: (8.66004, 4.0526, 23.8, 2.86329, 7.0243, 3.57999),
    3: (14.99997, 5.9379, 14.1, 0.39997, 14.1711, 1.07174),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.349e-03, -1.2086e-05, 6.4769e-08),
    2: (0.0, 1.5919e-05, -5.4715e-06, 0.0),
    4: (0.0, 1.4657e-04, 7.1237e-05, 1.4782e-07),
    5: (-2.0128, 2.0186e-03, -5.4178e-05, -3.6814e-05),
    7: (0.0, -4.0422e-03, 1.5411e-04, -1.0696e-04),
    9: (-0.5955, -8.007e-04, -4.3732e-05, 1.1379e-05),
    12: (-1.0857, 7.8164e-04, 0.0, 0.0),
    13: (0.0, 5.0292e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-10.1661, 0.8, (1.53071, 55.69)),  # 1
        (8.639, 0.7, (1.7629, 15.8)),
        (18.2042, 0.8, (1.53071, 55.69)),
        (9.6743, d4, None),
        (3.2475, 1.2, (1.53071, 55.69)),  # 5
        (67.6695, 0.15, (1.63387, 23.38)),
        (3.9299, 1.1873, None),
        (INF, 0.6, None),  # 8: stop
        (10.0527, 1.0, (1.7432, 49.34)),
        (-14.2047, d10, None),  # 10
        (-8.5167, 1.2, (1.53071, 55.69)),
        (-4.5545, d12, None),
        (-7.2248, 0.6, (1.53071, 55.69)),
        (4842.0193, 0.3, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.39127, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-4")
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

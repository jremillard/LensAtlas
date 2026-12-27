"""US8780451B2/embodiment-2: zoom lens, 8 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16
    1: (14.4901, 3.64081, 41.1705, 17.1452, 3.1505, 6.1365, 14.198715),
    2: (24.234, 5.30486, None, 6.6315, 8.9183, 6.1547, 14.198586),
    3: (40.5302, 5.82421, None, 0.6, 17.7188, 7.8054, 14.198091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.2066e-05, -1.76669e-07, 0.0, 0.0),
    2: (0.0, 2.37301e-05, 4.41999e-07, 0.0, 0.0),
    5: (0.0, -1.43956e-04, 1.78509e-06, 0.0, 0.0),
    6: (0.0, -7.82448e-05, 1.98131e-06, 0.0, 0.0),
    7: (0.0, -2.77853e-05, 3.01868e-07, 0.0, 0.0),
    8: (0.0, 9.37123e-05, -1.02967e-07, 8.87091e-09, -6.7456e-11),
    13: (0.0, -1.64682e-04, 6.28293e-07, 0.0, 0.0),
    14: (0.0, -1.42056e-04, -1.38794e-07, 0.0, 0.0),
    15: (0.0, 1.88815e-05, -5.91514e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (24.2641, 0.9, (1.81, 41)),  # 1
        (10.3893, 5.2825, None),
        (-26.1393, 0.6, (1.618, 63.4)),
        (55.8234, 0.2, None),
        (12.4589, 1.3657, (2.0196, 21.5)),  # 5
        (17.9307, d6, None),
        (11.9124, 3.0809, (1.772, 50)),
        (-72.9773, 1.5, None),
        (INF, 1.5, None),  # 9: stop
        (578.367, 0.3, (1.8061, 33.3)),  # 10
        (7.325, 2.6438, (1.497, 81.6)),
        (-14.7664, d12, None),
        (-93.8491, 0.5, (1.54, 56)),
        (13.1294, d14, None),
        (40.6889, 3.0648, (1.854, 40.4)),  # 15
        (-64.4897, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8780451B2/embodiment-2")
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

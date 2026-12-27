"""US8885265B2/embodiment-6: zoom lens, 6 elements, 5.006 to 18.632 mm, f/3.22 to 6.82. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.0059, 3.2231, 38.4368, 13.0154, 3.7214, 3.1633, 0.419729),
    2: (9.5987, 4.41323, None, 4.7237, 8.0328, 3.2368, 0.414204),
    3: (18.6322, 6.82326, None, 0.5, 16.8399, 2.9101, 0.406339),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -2.03919e-04, 2.2929e-05, -2.16799e-06, 5.29717e-08, -3.5093e-09, 4.91636e-10, -1.40233e-11),
    4: (0.0, -6.68826e-04, 6.09261e-05, -8.82203e-06, 4.7835e-07, -8.92087e-09, 0.0, 0.0),
    9: (0.0, -2.92447e-03, -2.99795e-05, -7.63346e-05, 2.54472e-05, -3.98085e-06, 0.0, 0.0),
    11: (0.0, 2.86077e-04, -1.51602e-04, 2.29024e-05, -1.37883e-06, 2.86256e-08, 0.0, 0.0),
    12: (0.0, 1.29488e-03, -3.16584e-04, 3.82581e-05, -2.02056e-06, 3.82556e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (83.0569, 0.3, (1.72916, 54.7)),  # 1
        (5.5458, 1.8536, None),
        (10.2011, 1.3964, (1.6355, 23.9)),
        (23.7092, d4, None),
        (INF, -0.2, None),  # 5: stop
        (4.7554, 1.5108, (1.72916, 54.7)),
        (-6.9269, 0.5624, (1.62004, 36.3)),
        (28.5181, 0.3959, None),
        (7.6455, 1.1376, (1.6355, 23.9)),
        (3.7686, d10, None),  # 10
        (49.4261, 1.6331, (1.5431, 56)),
        (-12.0728, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8885265B2/embodiment-6")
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

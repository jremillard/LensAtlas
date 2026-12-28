"""US8203799B2/example-8: zoom lens, 8 elements, 6.417 to 18.473 mm, f/2.98 to 5.97. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (6.41661, 2.9791, 34.8, 8.28392, 1.2, 0.6, 3.85489),
    2: (10.74094, 4.1204, 21.3, 3.70662, 3.76658, 2.99906, 2.6123),
    3: (18.47266, 5.97, 12.6, 0.3, 6.6353, 5.53816, 1.25861),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 9.6773e-04, -8.1145e-07, -7.0577e-08),
    2: (0.0, -4.3088e-04, 0.0, 0.0),
    4: (0.0, 6.9286e-04, 1.9123e-05, 8.5575e-08),
    5: (0.0, -3.238e-03, -3.2052e-04, -5.8883e-06),
    6: (0.0, -5.5496e-03, -1.2888e-05, 3.067e-06),
    10: (0.0, 5.9801e-03, -6.1655e-04, 0.0),
    14: (0.0, -5.4142e-04, 1.0651e-05, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-10.4558, 0.7, (1.53071, 55.69)),  # 1
        (11.2219, 0.4, (1.63387, 23.38)),
        (23.977, 0.6, (1.53071, 55.69)),
        (33.0045, d4, None),
        (6.286, 1.7, (1.85135, 40.1)),  # 5
        (-36.2083, 0.3, None),
        (INF, 0.2, None),  # 7: stop
        (5.3791, 0.8, (1.7725, 49.6)),
        (19.3338, 0.1, (1.63387, 23.38)),
        (2.9288, d10, None),  # 10
        (-32.2264, 0.7, (1.53071, 55.69)),
        (18.6991, d12, None),
        (17.6682, 2.8, (1.7432, 49.34)),
        (-12.9541, d14, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.50083, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-8")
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

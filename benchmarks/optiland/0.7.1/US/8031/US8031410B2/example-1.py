"""US8031410B2/example-1: zoom lens, 7 elements, 5 to 21.74 mm, f/2.84 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (5.0, 2.84, 42.52, 16.91, 6.35, 0.75),
    2: (11.5, 4.09, None, 4.67, 6.76, 5.19),
    3: (21.74, 6.0, None, 0.1, 7.54, 11.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.87813e-04, 2.47626e-05, -6.27904e-07, 4.8446e-09),
    2: (0.0, -1.04797e-03, 2.14391e-05, 3.92387e-07, -4.18151e-08),
    3: (0.0, -8.7478e-04, 0.0, 0.0, 0.0),
    4: (0.0, -7.87833e-04, 0.0, 0.0, 0.0),
    6: (-0.361, -3.40502e-04, 5.75448e-06, -2.15507e-07, 0.0),
    12: (-0.348, -7.14649e-04, -2.6968e-05, -6.73354e-06, 5.90625e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-500.0, 0.7, (1.85135, 40.1)),  # 1
        (5.921, 1.9, None),
        (17.188, 1.73, (2.1022, 16.8)),
        (67.084, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.295, 2.4, (1.51633, 64.14)),
        (21.396, 0.5, (1.90366, 31.32)),
        (4.929, 2.15, (1.56883, 56.36)),
        (-24.678, 0.1, None),
        (11.351, 1.57, (1.497, 81.54)),  # 10
        (-51.004, d11, None),
        (-3.4, 1.0, (1.497, 81.54)),
        (-5.582, d13, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),  # 15
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8031410B2/example-1")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

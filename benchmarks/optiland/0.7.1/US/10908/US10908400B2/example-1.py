"""US10908400B2/example-1: zoom lens, 9 elements, 2.25 to 12.04 mm, f/1.44 to 2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17
    1: (2.25, 1.44, 40.5, 1.06, 11.09, 4.94, 1.77),
    2: (7.12, 2.01, None, 9.18, 2.97, 2.97, 3.74),
    3: (12.04, 2.58, None, 10.74, 1.4, 1.0, 5.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.29709e-03, 1.32144e-05, -1.02709e-05, 6.43379e-07, -4.25073e-08),
    12: (0.0, 4.56386e-04, 5.69296e-06, -5.33974e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (20.341, 3.81, (1.7725, 49.6)),  # 1
        (-81.033, 0.6, (1.95906, 17.5)),
        (494.995, d3, None),
        (-144.031, 0.4, (2.001, 29.1)),
        (4.864, 2.2, None),  # 5
        (-14.518, 0.35, (1.7725, 49.6)),
        (16.027, 0.48, None),
        (12.802, 1.35, (1.95906, 17.5)),
        (-59.102, d9, None),
        (INF, d10, None),  # 10: stop
        (4.58, 2.13, (1.58313, 59.4)),
        (-16.321, 0.15, None),
        (5.039, 1.72, (1.497, 81.5)),
        (27.781, 0.4, (2.00069, 25.5)),
        (3.26, 0.47, None),  # 15
        (6.829, 1.19, (1.6968, 55.5)),
        (-17.276, d17, None),
        (INF, 1.1, (1.51, 60)),
        (INF, 1.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10908400B2/example-1")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

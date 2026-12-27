"""US10908400B2/example-6: zoom lens, 9 elements, 2.41 to 14.26 mm, f/1.44 to 2.54. Optiland 0.7.1.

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
    1: (2.41, 1.44, 37.8, 0.82, 10.13, 5.88, 1.61),
    2: (8.28, 1.97, None, 8.56, 2.39, 3.7, 3.79),
    3: (14.26, 2.54, None, 9.95, 1.0, 1.52, 5.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -8.50359e-04, -2.41097e-06, -1.36176e-06, 8.44797e-08, -3.34219e-09),
    12: (0.0, 7.83595e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (15.895, 3.25, (1.7725, 49.6)),  # 1
        (-142.878, 0.7, (1.95906, 17.5)),
        (108.644, d3, None),
        (108.363, 0.4, (2.001, 29.1)),
        (4.255, 2.29, None),  # 5
        (-8.593, 0.35, (1.91082, 35.3)),
        (57.441, 0.38, None),
        (18.727, 1.33, (1.95906, 17.5)),
        (-17.924, d9, None),
        (INF, d10, None),  # 10: stop
        (5.121, 2.57, (1.55332, 71.7)),
        (-11.998, 0.15, None),
        (4.401, 2.09, (1.497, 81.5)),
        (40.127, 0.35, (2.001, 29.1)),
        (3.275, 0.49, None),  # 15
        (7.743, 1.31, (1.497, 81.5)),
        (-9.887, d17, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 1.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10908400B2/example-6")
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

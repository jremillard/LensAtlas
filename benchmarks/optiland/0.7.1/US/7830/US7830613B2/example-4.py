"""US7830613B2/example-4: zoom lens, 10 elements, 5.07 to 34.27 mm, f/3.13 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d18
    1: (5.07, 3.13, 40.67, 0.25, 10.75, 3.95, 2.32),
    2: (12.88, 4.0, None, 6.12, 4.11, 2.55, 6.98),
    3: (34.27, 6.1, None, 11.26, 1.7, 15.5, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-18.466, 1.55007e-04, -1.83466e-05, 0.0),
    7: (0.0, 7.83716e-04, -4.73526e-05, 0.0),
    11: (-0.939, 6.11342e-04, 2.85705e-05, 0.0),
    12: (0.0, -5.68675e-04, 3.14012e-05, 0.0),
    16: (-0.686, 5.5714e-03, 1.49217e-04, 3.1123e-05),
    17: (0.0, 2.41648e-05, 1.36418e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (17.289, 0.9, (1.84666, 23.78)),  # 1
        (10.848, 3.34, (1.788, 47.37)),
        (84.961, d3, None),
        (50.541, 0.7, (1.883, 40.76)),
        (4.432, 2.75, None),  # 5
        (-14.354, 0.5, (1.52542, 55.78)),
        (22.468, 0.1, None),
        (9.152, 1.3, (1.94595, 17.98)),
        (21.0, d9, None),
        (INF, 0.0, None),  # 10: stop
        (5.298, 1.47, (1.58313, 59.38)),
        (-44.231, 0.1, None),
        (4.321, 1.6, (1.51633, 64.14)),
        (-15.0, 0.5, (1.90366, 31.31)),
        (3.5, 1.11, (1.68893, 31.07)),  # 15
        (6.162, d16, None),
        (10.5, 1.69, (1.52542, 55.78)),
        (75.647, d18, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830613B2/example-4")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

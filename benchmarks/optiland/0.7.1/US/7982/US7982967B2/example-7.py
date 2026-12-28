"""US7982967B2/example-7: zoom lens, 11 elements, 4.39 to 35.84 mm, f/2.75 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d25
    1: (4.39, 2.75, 38.47, 0.7, 35.3, 9.92, 5.84, 5.5, 1.002872),
    2: (13.75, 3.75, 15.74, 16.48, 11.51, 5.81, 5.22, 14.75, 1.004777),
    3: (125.92, 6.0, 1.76, 55.87, 1.93, 1.49, 32.13, 3.42, 1.023721),
    4: (5.74, 2.96, 34.04, 2.94, 27.5, 8.23, 6.7, 6.55, 1.004919),
    5: (35.84, 4.63, 6.17, 36.93, 2.5, 6.55, 4.7, 22.6, 1.020329),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.774474, -2.49188e-05, -1.48696e-07, 3.86239e-09),
    14: (10.7707, 7.88392e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (109.87, 1.7, (1.8061, 33.3)),  # 1
        (47.383, 5.3, (1.497, 81.5)),
        (-431.126, 0.2, None),
        (48.175, 3.3, (1.60311, 60.6)),
        (347.98, d5, None),  # 5
        (89.863, 1.0, (1.883, 40.8)),
        (8.674, 5.4, None),
        (-41.171, 0.7, (1.883, 40.8)),
        (29.535, 0.2, None),
        (17.572, 2.2, (1.94595, 18)),  # 10
        (116.349, d11, None),
        (INF, d12, None),  # 12: stop
        (9.006, 3.0, (1.58313, 59.4)),
        (-36.04, 2.02, None),
        (22.063, 0.7, (1.84666, 23.9)),  # 15
        (8.394, 0.7, None),
        (83.073, 2.0, (1.48749, 70.2)),
        (-27.942, 0.3, None),
        (INF, d19, None),
        (18.534, 2.0, (1.48749, 70.2)),  # 20
        (36.405, d21, None),
        (14.99, 1.0, (1.48749, 70.2)),
        (21.174, 1.77, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7982967B2/example-7")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

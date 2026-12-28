"""US8988782B2/example-2: zoom lens, 8 elements, 3.69 to 18.4 mm, f/2.88 to 6.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.83, 17.04, 1.13, 1.91, 3.49),
    2: (10.9, 4.47, 19.57, 3.27, 7.25, 4.06, 3.71),
    3: (18.4, 6.06, 11.89, 1.0, 9.35, 11.07, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (724930.0, -1.88665e-04, 2.73911e-06, -2.5309e-08, 9.06436e-11),
    2: (-1.6752, 8.08558e-04, -1.57124e-05, 3.07847e-07, -3.32322e-09),
    6: (-0.174492, -2.32209e-04, -8.18348e-06, 2.12952e-06, -2.04114e-07),
    7: (10841.0, 5.10371e-04, -1.13661e-05, 3.35957e-06, -3.27356e-07),
    12: (0.00251329, -1.62065e-04, 1.08181e-05, -6.6936e-06, 6.63731e-07),
    15: (0.65568, -1.5242e-04, 1.25338e-05, -1.70536e-06, 8.11329e-08),
    17: (0.938925, 4.12324e-04, -1.82379e-05, 6.72135e-07, -9.42781e-09),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (7807.084, 0.7, (1.85135, 40.1)),  # 1
        (4.673, 2.37, None),
        (10.081, 1.72, (2.00272, 19.3)),
        (21.746, d4, None),
        (INF, -0.3, None),  # 5
        (6.04, 1.37, (1.83441, 37.3)),
        (-392.818, 0.2, None),
        (8.66, 1.1, (1.497, 81.5)),
        (28.543, 0.4, (1.92286, 20.9)),
        (4.683, 1.15, None),  # 10
        (-39.858, 0.94, (1.58313, 59.4)),
        (-6.785, 0.5, None),
        (INF, d13, None),  # 13: stop
        (19.51, 0.7, (1.55332, 71.7)),
        (10.124, d15, None),  # 15
        (25.156, 1.58, (1.58313, 59.4)),
        (-17.162, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988782B2/example-2")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

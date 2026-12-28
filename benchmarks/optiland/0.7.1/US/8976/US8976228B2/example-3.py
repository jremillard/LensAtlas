"""US8976228B2/example-3: zoom lens, 11 elements, 15.64 to 59.57 mm, f/2.88 to 5.94. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d21, d23
    1: (15.64, 2.88, 33.46, 1.0, 20.08, 0.5, 9.92, 5.41),
    2: (30.65, 4.58, 20.68, 7.62, 7.49, 5.63, 14.25, 6.73),
    3: (59.57, 5.94, 11.16, 19.81, 0.7, 1.18, 30.32, 5.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1967.12, 1.56634e-06, -2.85082e-09, 0.0, 0.0),
    8: (0.0439249, 6.18877e-06, 1.10403e-07, -5.35382e-10, 5.7748e-12),
    13: (-0.784128, 8.48751e-06, -3.57373e-07, 7.93069e-09, -2.03928e-10),
    14: (-197.472, 1.20159e-05, -1.42408e-07, -7.66982e-09, 0.0),
    23: (-2.36065, -1.42384e-05, -1.05254e-07, 9.12861e-10, -2.34e-12),
}  # fmt: skip


def rows(d6, d12, d20, d21, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (300.187, 1.7, (1.84666, 23.9)),  # 1
        (82.0, 0.12, None),
        (87.0, 2.8, (1.7725, 49.6)),
        (-566.162, 0.15, None),
        (48.774, 2.4, (1.7725, 49.6)),  # 5
        (167.526, d6, None),
        (537.928, 1.3, (1.84954, 40.1)),
        (15.093, 5.39, None),
        (-48.852, 0.9, (1.6968, 55.5)),
        (72.771, 0.15, None),  # 10
        (23.669, 2.2, (1.94595, 18)),
        (54.87, d12, None),
        (14.287, 2.6, (1.84954, 40.1)),
        (140.012, 0.15, None),
        (11.926, 3.6, (1.7725, 49.6)),  # 15
        (-157.866, 0.5, (1.80518, 25.5)),
        (7.261, 1.6, None),
        (-233.033, 1.7, (1.59282, 68.6)),
        (-32.336, 1.07, None),
        (INF, d20, None),  # 20: stop
        (INF, d21, None),
        (962.619, 4.4, (1.6935, 53.2)),
        (-35.905, d23, None),
        (INF, 3.25, (1.51633, 64.1)),
        (INF, 2.28, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976228B2/example-3")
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

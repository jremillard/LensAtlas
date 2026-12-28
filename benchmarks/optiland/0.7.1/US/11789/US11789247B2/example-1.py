"""US11789247B2/example-1: zoom lens, 8 elements, 6 to 12.38 mm, f/2.88 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d15
    1: (6.0, 2.88, 46.45, 7.64, 3.34, 2.45, 1.7),
    2: (9.05, 4.22, 39.34, 3.16, 4.24, 5.48, 1.47),
    3: (12.38, 5.05, 32.51, 0.82, 5.16, 8.72, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.36439e-05, 3.41103e-06, -9.54119e-08, 1.28048e-09, -7.35758e-12, 0.0),
    2: (-1.24102, 5.48667e-04, 1.16108e-05, -1.97426e-07, 3.70591e-09, 9.34613e-11, -4.05034e-12),
    7: (0.0, 1.64476e-04, 3.78316e-05, -2.00105e-06, 2.94231e-07, 0.0, 0.0),
    8: (0.0, 1.08433e-03, 7.32778e-05, -5.20671e-06, 9.5419e-07, 0.0, 0.0),
    13: (0.0, 3.19027e-04, -4.58444e-06, 1.72664e-07, -4.28575e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (24.469, 0.85, (1.88202, 37.2)),  # 1
        (5.27, 5.12, None),
        (-13.042, 0.55, (1.51633, 64.1)),
        (15.996, 2.2, (2.001, 29.1)),
        (-55.489, d5, None),  # 5
        (INF, 0.3, None),  # 6: stop
        (5.724, 2.34, (1.85135, 40.1)),
        (46.456, 1.02, None),
        (165.815, 0.4, (2.0033, 28.3)),
        (4.081, 2.72, (1.59282, 68.6)),  # 10
        (-9.494, d11, None),
        (-17.126, 0.5, (1.76802, 49.2)),
        (-129.193, d13, None),
        (28.782, 2.7, (1.72916, 54.7)),
        (-47.021, d15, None),  # 15
        (INF, 0.59, (1.51633, 64.1)),
        (INF, 0.71, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11789247B2/example-1")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

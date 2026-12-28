"""US11789247B2/example-7: zoom lens, 8 elements, 5.63 to 12.38 mm, f/2.88 to 5.05. Optiland 0.7.1.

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
    1: (5.63, 2.88, 48.27, 10.02, 3.16, 2.47, 2.46),
    2: (8.78, 4.22, 40.18, 4.13, 3.72, 6.24, 2.18),
    3: (12.38, 5.05, 32.51, 0.83, 4.82, 9.41, 1.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.0717e-05, -2.85713e-06, 5.02508e-08, -3.81457e-10, 7.33573e-13, 0.0),
    2: (-1.24102, 3.9684e-04, 8.12447e-06, -7.05549e-07, 2.23124e-08, -2.66763e-10, 2.66619e-13),
    7: (0.0, 8.43915e-05, 3.26318e-05, -2.01858e-06, 2.88916e-07, 0.0, 0.0),
    8: (0.0, 9.5114e-04, 5.74619e-05, -3.62256e-06, 8.31994e-07, 0.0, 0.0),
    13: (0.0, 2.97058e-04, -7.8337e-06, 4.69427e-07, -1.4792e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (37.875, 0.85, (1.88202, 37.2)),  # 1
        (5.706, 5.64, None),
        (-19.128, 0.55, (1.48749, 70.2)),
        (17.432, 2.4, (2.0033, 28.3)),
        (-80.496, d5, None),  # 5
        (INF, 0.3, None),  # 6: stop
        (5.45, 2.5, (1.83441, 37.3)),
        (78.786, 0.86, None),
        (-55.812, 0.4, (2.0033, 28.3)),
        (3.799, 2.99, (1.59282, 68.6)),  # 10
        (-9.321, d11, None),
        (-22.221, 0.5, (1.88202, 37.2)),
        (-140.117, d13, None),
        (33.921, 2.31, (1.883, 40.8)),
        (-60.268, d15, None),  # 15
        (INF, 0.59, (1.51633, 64.1)),
        (INF, 0.71, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11789247B2/example-7")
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

"""US7623306B2/example-3: zoom lens, 9 elements, 5.06 to 48.7 mm, f/3.28 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.06, 3.28, 39.945, 0.3, 15.14, 2.27, 4.42),
    2: (8.86, 4.47, 23.69, 3.35, 11.64, 9.1, 3.12),
    3: (15.96, 5.52, 13.485, 8.46, 8.26, 13.84, 2.93),
    4: (28.69, 6.12, 7.64, 14.29, 5.48, 16.29, 2.74),
    5: (48.7, 6.0, 4.525, 18.62, 1.38, 15.91, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.03825e-05, -1.09686e-08, 1.03239e-10, -7.0548e-13, 0.0),
    4: (0.0, 2.53758e-05, -2.04119e-06, -5.21683e-09, 1.10039e-09, -1.40661e-11),
    5: (0.0, 1.79565e-04, 5.9284e-06, -2.40236e-07, 7.83407e-10, -2.27842e-10),
    8: (0.0, -2.85375e-04, -6.34205e-06, 3.63832e-07, -6.27532e-09, 7.03393e-11),
    10: (0.0, -3.49019e-04, 1.94245e-05, 2.17727e-06, -1.06653e-07, 4.92651e-08),
    11: (0.0, 1.2994e-03, 5.92894e-05, 4.07093e-06, -1.60185e-07, 1.4604e-07),
    15: (2.172, 7.72343e-05, -1.12668e-06, -4.04629e-07, 7.67814e-09, 0.0),
    16: (-0.705, 1.42731e-04, -8.06584e-06, -3.02058e-07, 8.22055e-09, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (23.99, 0.6, (1.94595, 17.98)),  # 1
        (20.019, 3.61, (1.59201, 67.02)),
        (-81.323, d3, None),
        (-120.343, 0.8, (1.85135, 40.1)),
        (7.138, 2.77, None),  # 5
        (-48.976, 1.72, (1.94595, 17.98)),
        (-12.251, 0.7, (1.77377, 47.17)),
        (1310.386, d8, None),
        (INF, 0.0, None),  # 9: stop
        (4.648, 2.44, (1.59201, 67.02)),  # 10
        (-25.249, 0.1, None),
        (8.391, 1.69, (1.497, 81.54)),
        (-9.075, 0.41, (1.62004, 36.26)),
        (3.396, d14, None),
        (19.261, 2.73, (1.58313, 59.38)),  # 15
        (-15.256, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7623306B2/example-3")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

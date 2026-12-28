"""US7961405B2/example-2: zoom lens, 7 elements, 4 to 23.45 mm, f/2.77 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (4.0, 2.77, 36.88, 16.23, 3.28, 3.2),
    2: (10.94, 4.46, 19.5, 4.08, 11.29, 3.12),
    3: (23.45, 6.83, 9.38, 0.35, 25.53, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (29.917, 6.18794e-05, 2.08972e-06, -4.02488e-08, 1.98523e-10),
    2: (-2.60102, 1.43378e-03, -1.99566e-05, 6.5708e-07, -1.044e-08),
    5: (-0.253141, -2.83935e-04, -6.04981e-06, 2.34633e-07, -1.61569e-08),
    14: (-7456.79, 2.3697e-04, -2.67527e-05, 1.27469e-06, -2.42672e-08),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-61.685, 1.05, (1.84954, 40.1)),  # 1
        (5.583, 1.69, None),
        (9.252, 1.7, (1.92286, 18.9)),
        (19.812, d4, None),
        (5.838, 1.56, (1.84954, 40.1)),  # 5
        (63.668, 0.2, None),
        (7.781, 1.1, (1.6968, 55.5)),
        (-52.713, 0.4, (1.80518, 25.4)),
        (4.016, 0.82, None),
        (67.637, 0.9, (1.6968, 55.5)),  # 10
        (-15.129, 0.5, None),
        (INF, 0.0, None),  # 12: stop
        (INF, d13, None),
        (133.955, 1.7, (1.6935, 53.2)),
        (-18.619, d15, None),  # 15
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7961405B2/example-2")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

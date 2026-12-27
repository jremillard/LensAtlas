"""US12625353B2/example-5: zoom lens, 12 elements, 14.4 to 29.1 mm, f/4.1 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19, d21
    1: (14.4, 4.1, 43.34, 15.56, 2.53, 2.87, 2.39),
    2: (20.14, 5.03, None, 8.28, 3.55, 3.74, 7.77),
    3: (29.1, 6.4, None, 1.0, 7.06, 2.89, 12.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.05129e-04, 1.14729e-06, -1.08302e-08),
    4: (0.0, -1.52229e-04, 7.52009e-07, -1.12431e-08),
    18: (0.0, 3.54205e-04, 6.63452e-06, -4.7274e-08),
    19: (0.0, 2.83084e-04, 3.72348e-06, -3.73362e-08),
}  # fmt: skip


def rows(d6, d15, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (177.461, 1.0, (1.7725, 49.6)),  # 1
        (10.149, 4.7, None),
        (2488.244, 2.5, (1.5311, 55.9)),
        (35.412, 0.48, None),
        (60.238, 3.41, (2.0509, 26.9)),  # 5
        (-118.172, d6, None),
        (123.77, 3.0, (1.48749, 70.2)),
        (-42.89, 2.49, None),
        (18.646, 2.92, (1.6968, 55.5)),
        (-16.758, 1.0, (1.90043, 37.4)),  # 10
        (-63.758, 1.98, None),
        (INF, 4.06, None),  # 12: stop
        (27.377, 1.5, (1.83481, 42.7)),
        (8.44, 3.35, (1.497, 81.5)),
        (-27.234, d15, None),  # 15
        (-31.899, 1.0, (1.62588, 35.7)),
        (100.369, 1.33, None),
        (-9.441, 2.0, (1.5311, 55.9)),
        (-14.098, d19, None),
        (-234.28, 1.21, (1.83481, 42.7)),  # 20
        (-70.668, d21, None),
        (-124.344, 4.35, (1.7, 48.1)),
        (-25.845, 11.54, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12625353B2/example-5")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

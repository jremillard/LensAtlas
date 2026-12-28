"""US8736969B2/embodiment-6: zoom lens, 28 elements, 4.7 to 42.3 mm, f/1.9 to 2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 35

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32, d34
    1: (4.7, 1.9, 49.48, 0.46, 43.59, 10.51, 0.42),
    2: (42.3, 2.06, 7.41, 40.76, 3.71, 0.31, 10.2),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (6.5224, -3.40264e-06, 4.2761e-07, 4.23765e-09, -1.49719e-11, -2.56601e-12, 9.45187e-16, 2.51021e-16, -1.64736e-18),
    10: (-1.65695, 4.33724e-07, -1.39543e-07, 2.25435e-08, -4.32716e-10, -1.47654e-11, 8.0063e-13, -1.25067e-14, 4.53467e-17),
}  # fmt: skip


def rows(d20, d29, d32, d34):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (165.849, 2.5, (1.7725, 49.6)),  # 1
        (36.36, 18.13, None),
        (183.661, 1.85, (1.755, 52.3)),
        (64.874, 14.47, None),
        (-90.184, 1.75, (1.816, 46.6)),  # 5
        (1756.478, 0.2, None),
        (120.118, 5.46, (1.76182, 26.5)),
        (787.587, 2.35, None),
        (2156.112, 8.09, (1.62041, 60.3)),
        (-81.796, 5.04, None),  # 10
        (295.901, 9.76, (1.497, 81.5)),
        (-92.284, 1.65, (1.801, 35)),
        (-121.041, 0.2, None),
        (96.813, 1.65, (2.0033, 28.3)),
        (49.087, 13.84, (1.497, 81.5)),  # 15
        (-712.253, 0.2, None),
        (137.308, 8.08, (1.48749, 70.2)),
        (-189.895, 0.2, None),
        (93.63, 8.96, (1.62041, 60.3)),
        (-165.878, d20, None),  # 20
        (36.239, 0.75, (1.883, 40.8)),
        (24.388, 2.73, None),
        (147.885, 0.75, (1.883, 40.8)),
        (16.833, 4.88, None),
        (-64.198, 5.64, (1.76182, 26.5)),  # 25
        (-13.083, 0.8, (1.883, 40.8)),
        (-602.692, 0.2, None),
        (34.611, 2.34, (1.78472, 25.7)),
        (191.329, d29, None),
        (-27.266, 0.75, (1.7725, 49.6)),  # 30
        (51.141, 1.9, (1.80809, 22.8)),
        (-165.052, d32, None),
        (314.871, 2.03, (1.58913, 61.1)),
        (-189.004, d34, None),
        (INF, 1.0, None),  # 35: stop
        (102.929, 3.95, (1.6485, 53)),
        (-78.141, 0.2, None),
        (61.204, 6.46, (1.51742, 52.4)),
        (-30.501, 1.2, (1.83481, 42.7)),
        (-164.664, 32.0, None),  # 40
        (99.273, 5.08, (1.6485, 53)),
        (-40.633, 4.6, None),
        (-38.211, 1.2, (1.883, 40.8)),
        (23.622, 6.34, (1.51633, 64.1)),
        (-53.232, 0.19, None),  # 45
        (36.618, 8.04, (1.48749, 70.2)),
        (-23.147, 1.2, (1.883, 40.8)),
        (-125.102, 0.2, None),
        (120.257, 5.75, (1.62041, 60.3)),
        (-34.145, 4.0, None),  # 50
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 8.17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736969B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

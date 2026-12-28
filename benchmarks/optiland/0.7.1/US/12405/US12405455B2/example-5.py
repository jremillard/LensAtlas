"""US12405455B2/example-5: zoom lens, 27 elements, 16 to 71.93 mm, f/2.99 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d33
    1: (16.0, 2.99, 44.18, 1.0, 29.7, 2.74, 7.77),
    2: (33.31, 3.0, 25.03, 17.78, 7.9, 5.44, 10.08),
    3: (71.93, 3.0, 12.2, 30.19, 2.0, 1.24, 7.77),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.616535, 9.53347e-08, 2.0029e-11, -3.07226e-15),
    9: (-809.015, 7.34432e-07, 1.86751e-10, -1.44173e-13),
    19: (-19351.7, 8.47692e-06, -7.51813e-09, 2.17579e-11),
}  # fmt: skip


def rows(d18, d25, d28, d33):
    """Surfaces 1 to 48: radius, thickness, (index, Abbe number)."""
    return [
        (78.953, 2.8, (1.7725, 49.6)),  # 1
        (42.025, 21.29, None),
        (68.913, 2.2, (1.7725, 49.6)),
        (44.989, 20.1, None),
        (353.478, 2.2, (1.7725, 49.6)),  # 5
        (102.861, 4.67, (1.92286, 18.9)),
        (143.293, 10.0, None),
        (143.296, 8.54, (1.497, 81.5)),
        (-660.058, 10.16, None),
        (126.072, 12.33, (1.618, 63.3)),  # 10
        (-89.566, 2.02, None),
        (-385.544, 2.0, (1.80518, 25.4)),
        (67.762, 3.01, (1.497, 81.5)),
        (66.178, 4.38, None),
        (93.903, 10.0, (1.59522, 67.7)),  # 15
        (-116.798, 0.2, None),
        (79.466, 7.23, (1.73, 49)),
        (-204.448, d18, None),
        (1243.24, 1.3, (1.7725, 49.6)),
        (23.783, 10.0, None),  # 20
        (-42.047, 0.9, (1.7725, 49.6)),
        (29.864, 4.04, (1.84666, 23.8)),
        (-71.594, 2.91, None),
        (-18.875, 0.9, (1.801, 35)),
        (-26.589, d25, None),  # 25
        (-33.939, 0.9, (1.72916, 54.7)),
        (54.755, 2.93, (1.84666, 23.8)),
        (1294.668, d28, None),
        (INF, 1.85, None),  # 29: stop
        (700.247, 4.17, (1.816, 46.6)),  # 30
        (-56.385, 0.2, None),
        (320.448, 3.94, (1.51742, 52.4)),
        (-53.596, d33, None),
        (53.543, 8.45, (1.48749, 70.2)),
        (-35.854, 1.2, (2.00069, 25.5)),  # 35
        (-224.787, 0.2, None),
        (28.978, 3.77, (1.53172, 48.8)),
        (35.232, 20.7, None),
        (265.405, 6.25, (1.51823, 58.9)),
        (-64.862, 14.34, None),  # 40
        (109.038, 8.83, (1.497, 81.5)),
        (-21.348, 0.85, (1.95375, 32.3)),
        (-120.445, 2.16, None),
        (1741.197, 6.19, (1.92286, 18.9)),
        (-34.707, 0.85, (2.001, 29.1)),  # 45
        (100.346, 1.04, None),
        (49.126, 6.84, (1.497, 81.5)),
        (-56.043, 39.96, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12405455B2/example-5")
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

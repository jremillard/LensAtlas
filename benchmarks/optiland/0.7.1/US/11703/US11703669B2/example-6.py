"""US11703669B2/example-6: zoom lens, 14 elements, 4.68 to 140.11 mm, f/2.06 to 4.64. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d24, d27, d29
    1: (4.68, 2.06, 35.2, 0.57, 43.31, 12.97, 4.73, 0.99384),
    2: (42.83, 4.06, 4.41, 29.98, 6.18, 7.55, 17.87, 1.00499),
    3: (140.11, 4.64, 1.35, 37.34, 1.44, 19.07, 3.74, 0.940948),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    12: (45.5044, -2.23074e-06, -3.29714e-07, -3.30553e-09, 0.0, 0.0, 0.0, -3.94506e-17),
    19: (-0.0602098, -6.97267e-05, -3.78488e-07, -4.17413e-09, 0.0, 0.0, 0.0, -4.0912e-16),
    20: (16.3338, 7.00577e-05, -1.09817e-07, 1.61937e-09, 0.0, 0.0, 0.0, -4.45716e-16),
    25: (8.32144, -1.06272e-04, -3.79508e-07, -5.42754e-08, 0.0, 0.0, 0.0, 2.41326e-14),
}  # fmt: skip


def rows(d11, d17, d24, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (141.365, 1.75, (1.90525, 35)),  # 1
        (49.187, 5.88, (1.51556, 78.9)),
        (-322.229, 0.17, None),
        (51.07, 1.01, (1.82856, 22)),
        (58.195, 0.17, None),  # 5
        (54.796, 2.91, (1.49048, 83)),
        (442.754, 0.17, None),
        (33.946, 1.03, (1.70537, 35.1)),
        (28.339, 0.17, None),
        (28.248, 3.74, (1.48952, 83.1)),  # 10
        (103.485, d11, None),
        (61.742, 0.52, (1.95375, 32.3)),
        (8.019, 4.89, None),
        (-14.12, 1.6, (1.69963, 55.3)),
        (28.617, 0.37, None),  # 15
        (22.952, 2.05, (1.9457, 17.9)),
        (-95.051, d17, None),
        (INF, 1.6, None),  # 18: stop
        (9.838, 4.38, (1.53775, 74.7)),
        (-48.741, 1.72, None),  # 20
        (25.174, 1.23, (1.96866, 30.6)),
        (8.82, 1.2, None),
        (14.561, 3.41, (1.62833, 46)),
        (106.645, d24, None),
        (20.47, 4.51, (1.55332, 71.7)),  # 25
        (-7.686, 1.8, (1.6222, 42.7)),
        (-28.127, d27, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11703669B2/example-6")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

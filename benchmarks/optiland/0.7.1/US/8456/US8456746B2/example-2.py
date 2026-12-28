"""US8456746B2/example-2: zoom lens, 28 elements, 4.45 to 57.85 mm, f/2 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d21, d30, d33
    1: (4.45, 2.0, 51.02, 0.91, 42.27, 9.0),
    2: (57.85, 2.8, 5.43, 44.72, 6.22, 1.24),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-54.2173, -4.12872e-06, 1.90661e-06, -1.32181e-08, 3.73103e-11, 2.42261e-12, -1.91524e-13, 2.44378e-15, -6.77526e-19),
    11: (-2.28238, -6.36724e-07, -2.08837e-07, 5.61037e-10, 2.96604e-11, -1.11164e-11, 3.48782e-13, -3.18271e-16, -1.18721e-16),
}  # fmt: skip


def rows(d21, d30, d33):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.0, None),  # 1
        (227.195, 2.5, (1.7725, 49.6)),
        (33.736, 19.76, None),
        (311.589, 1.85, (1.755, 52.3)),
        (80.391, 13.54, None),  # 5
        (-80.728, 1.75, (1.755, 52.3)),
        (-17642.01, 1.3, None),
        (135.169, 6.62, (1.80518, 25.4)),
        (-339.711, 1.16, None),
        (328.904, 9.4, (1.51633, 64.1)),  # 10
        (-74.094, 11.86, None),
        (1211.778, 8.57, (1.48749, 70.2)),
        (-67.682, 1.65, (1.883, 40.8)),
        (-126.215, 0.2, None),
        (182.391, 1.65, (2.0033, 28.3)),  # 15
        (55.727, 10.56, (1.497, 81.5)),
        (-405.898, 0.2, None),
        (130.732, 9.01, (1.497, 81.5)),
        (-91.216, 0.2, None),
        (57.687, 7.79, (1.62041, 60.3)),  # 20
        (1234.5, d21, None),
        (52.721, 0.75, (1.883, 40.8)),
        (13.435, 3.29, None),
        (67.192, 0.75, (1.883, 40.8)),
        (36.49, 2.83, None),  # 25
        (-48.656, 4.75, (1.80518, 25.4)),
        (-12.99, 0.8, (1.883, 40.8)),
        (-1003.16, 0.2, None),
        (33.652, 2.54, (1.68893, 31.1)),
        (1299.417, d30, None),  # 30
        (-26.243, 0.75, (1.755, 52.3)),
        (52.073, 2.45, (1.80809, 22.8)),
        (-173.421, d33, None),
        (INF, 1.4, None),  # 34: stop
        (-1438.212, 3.38, (1.58913, 61.1)),  # 35
        (-65.0, 0.2, None),
        (-301.451, 3.38, (1.51742, 52.4)),
        (-58.843, 0.2, None),
        (217.057, 6.75, (1.51823, 58.9)),
        (-25.621, 1.2, (1.883, 40.8)),  # 40
        (-47.529, 32.5, None),
        (34.035, 6.83, (1.51742, 52.4)),
        (-82.561, 3.15, None),
        (6835.42, 1.2, (1.883, 40.8)),
        (22.127, 7.28, (1.51823, 58.9)),  # 45
        (-51.213, 0.24, None),
        (109.444, 5.31, (1.50127, 56.5)),
        (-25.177, 1.2, (1.90366, 31.3)),
        (-714.092, 5.16, None),
        (105.373, 3.62, (1.51633, 64.1)),  # 50
        (-57.1, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 5.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456746B2/example-2")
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

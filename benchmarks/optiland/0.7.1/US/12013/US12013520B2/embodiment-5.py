"""US12013520B2/embodiment-5: zoom lens, 23 elements, 4.8 to 90.38 mm, f/1.9 to 3.2. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d15, d22, d25, d31
    1: (4.8, 1.9, 48.88, 0.65, 44.54, 10.91, 47.34),
    2: (25.0, 1.9, 12.41, 44.48, 4.58, 14.81, 39.56),
    3: (90.38, 3.2, 3.48, 57.54, 5.04, 1.4, 39.46),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.985865, 1.65055e-06, 2.72984e-10, -1.59912e-12, 2.05384e-15, -1.33531e-18, 4.3844e-22, -5.74605e-26),
    8: (0.0856393, 1.27638e-06, 3.56375e-11, -2.61085e-13, 3.19591e-16, -6.2208e-19, 5.76595e-22, -1.9781e-25),
    16: (1.69447, 3.33697e-06, -1.25011e-07, 3.09929e-09, -3.56479e-11, 1.65108e-13, -3.63283e-19, -1.48745e-18),
    27: (-1.99815, -2.91474e-06, 1.06023e-09, -8.06391e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d22, d25, d31):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (497.603, 2.7, (1.8919, 37.1)),  # 1
        (35.568, 24.01, None),
        (-113.755, 2.1, (1.73364, 38.8)),
        (5514.945, 0.59, None),
        (87.558, 4.0, (1.89286, 20.4)),  # 5
        (155.426, 2.13, None),
        (96.933, 11.3, (1.497, 81.5)),
        (-125.033, 7.13, None),
        (119.003, 2.0, (1.85025, 30.1)),
        (48.605, 15.11, (1.43875, 94.7)),  # 10
        (-623.349, 0.3, None),
        (211.103, 12.49, (1.43387, 95.1)),
        (-64.747, 0.29, None),
        (81.91, 7.22, (1.76385, 48.5)),
        (4050.416, d15, None),  # 15
        (153.959, 0.95, (2.001, 29.1)),
        (17.223, 4.17, None),
        (-83.406, 7.12, (1.85896, 22.7)),
        (-12.289, 0.7, (1.883, 40.8)),
        (126.476, 0.3, None),  # 20
        (28.59, 2.29, (1.6398, 34.5)),
        (62.731, d22, None),
        (-30.338, 0.8, (1.755, 52.3)),
        (35.221, 2.87, (1.85478, 24.8)),
        (407.264, d25, None),  # 25
        (INF, 1.0, None),  # 26: stop
        (132.941, 5.69, (1.6993, 51.1)),
        (-42.957, 0.19, None),
        (35.394, 6.58, (1.59551, 39.2)),
        (-74.887, 1.0, (2.001, 29.1)),  # 30
        (94.767, d31, None),
        (1829.439, 3.42, (1.74077, 27.8)),
        (-51.54, 1.07, None),
        (1356.191, 0.9, (1.883, 40.8)),
        (25.728, 6.01, (1.51823, 58.9)),  # 35
        (-307.606, 0.2, None),
        (30.486, 9.07, (1.43875, 94.7)),
        (-29.448, 0.9, (2.001, 29.1)),
        (-246.965, 0.2, None),
        (55.73, 5.69, (1.48749, 70.2)),  # 40
        (-47.154, 4.0, None),
        (INF, 33.0, (1.60859, 45.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12013520B2/embodiment-5")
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

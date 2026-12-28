"""US11921268B2/example-1: zoom lens, 27 elements, 20.7 to 50.26 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d17, d24, d27, d33
    1: (20.7, 2.25, 46.27, 1.0, 21.93, 5.26, 19.47),
    2: (30.69, 2.25, 35.19, 21.27, 8.56, 6.34, 11.48),
    3: (50.26, 2.25, 23.29, 41.54, 3.82, 1.31, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.73517e-06, -1.52063e-09, 7.6451e-13, -2.35615e-16, 3.23328e-20),
    9: (0.0, -1.76578e-06, 3.10072e-10, -6.02095e-14, 0.0, 0.0),
    29: (0.0, -2.41637e-06, 6.87661e-10, -2.69578e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d24, d27, d33):
    """Surfaces 1 to 48: radius, thickness, (index, Abbe number)."""
    return [
        (856.868, 2.8, (1.804, 46.5)),  # 1
        (39.683, 12.73, None),
        (105.94, 2.0, (1.76385, 48.5)),
        (50.554, 16.1, None),
        (-82.201, 1.7, (1.59522, 67.7)),  # 5
        (112.347, 4.31, None),
        (129.738, 8.02, (1.85478, 24.8)),
        (-266.748, 1.5, None),
        (99.577, 14.66, (1.53775, 74.7)),
        (-84.441, 4.01, None),  # 10
        (150.974, 2.0, (1.85478, 24.8)),
        (50.161, 13.39, (1.497, 81.5)),
        (-1126.158, 0.2, None),
        (116.163, 6.9, (1.43387, 95.1)),
        (-835.678, 1.24, None),  # 15
        (-23569.137, 9.55, (1.56384, 60.7)),
        (-73.041, d17, None),
        (841.013, 1.2, (1.76385, 48.5)),
        (33.77, 5.81, None),
        (-233.482, 1.0, (1.497, 81.5)),  # 20
        (34.072, 5.88, (1.95375, 32.3)),
        (702.154, 3.44, None),
        (-65.67, 1.1, (1.76385, 48.5)),
        (295.943, d24, None),
        (-85.169, 1.1, (1.883, 40.8)),  # 25
        (109.539, 3.03, (1.84666, 23.8)),
        (3278.217, d27, None),
        (INF, 1.5, None),  # 28: stop
        (60.765, 8.3, (1.801, 35)),
        (-93.531, 0.2, None),  # 30
        (-198.551, 7.11, (1.6228, 57)),
        (-38.722, 1.3, (1.95375, 32.3)),
        (-103.069, d33, None),
        (39.409, 9.81, (1.48749, 70.2)),
        (-236.532, 0.2, None),  # 35
        (58.119, 1.3, (2.0509, 26.9)),
        (27.013, 7.4, (1.43875, 94.7)),
        (96.143, 3.0, None),
        (235.461, 3.6, (1.80518, 25.4)),
        (-139.053, 1.0, None),  # 40
        (136.841, 7.43, (1.8081, 22.8)),
        (-28.893, 1.0, (2.00069, 25.5)),
        (-105.194, 2.65, None),
        (-151.77, 1.0, (2.001, 29.1)),
        (26.618, 7.47, (1.497, 81.5)),  # 45
        (226.498, 1.93, None),
        (39.661, 5.44, (1.59551, 39.2)),
        (209.269, 47.78, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11921268B2/example-1")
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

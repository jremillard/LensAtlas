"""US8867145B2/embodiment-5: zoom lens, 12 elements, 14.422 to 43.654 mm, f/3.62 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d23
    1: (14.4217, 3.62324, 39.7747, 0.4, 3.1446, 12.8594, 17.023763),
    2: (25.0911, 4.49954, None, 8.4039, 3.1955, 5.692, 26.356663),
    3: (43.654, 5.88048, None, 22.9412, 4.1494, 1.7884, 34.379336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-1.0, 3.31973e-05, -2.45043e-06, 5.5124e-08, -2.25928e-10),
    20: (-1.0, 8.10984e-05, -2.10215e-06, 3.77361e-08, -3.9027e-12),
}  # fmt: skip


def rows(d3, d9, d11, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (47.6504, 1.2, (1.84666, 23.8)),  # 1
        (31.6119, 7.0131, (1.713, 53.9)),
        (397.3984, d3, None),
        (43.4649, 0.7, (1.713, 53.9)),
        (9.0031, 6.1627, None),  # 5
        (-29.8621, 0.7, (1.713, 53.9)),
        (41.4587, 0.15, None),
        (18.6981, 3.5165, (1.80518, 25.5)),
        (-46.6421, d9, None),
        (-28.9719, 0.7, (1.834, 37.3)),  # 10
        (169.5301, d11, None),
        (79.9227, 1.6224, (1.618, 63.4)),
        (-38.8392, 1.3, None),
        (INF, 0.8, None),  # 14: stop
        (17.8924, 2.1178, (1.713, 53.9)),  # 15
        (-27.8422, 0.7, (1.80518, 25.5)),
        (60.1352, 7.2, None),
        (INF, 6.0389, None),
        (22.1889, 1.2, (1.52996, 55.9)),
        (22.3078, 0.8, None),  # 20
        (17.0325, 4.9109, (1.51823, 59)),
        (-12.2321, 0.7, (1.713, 53.9)),
        (271.5173, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8867145B2/embodiment-5")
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

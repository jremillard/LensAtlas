"""US9348125B2/embodiment-2: zoom lens, 13 elements, 1 to 2.708 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13, d16, d21, d23, d25
    1: (1.0001, 2.9144, 43.9743, 2.2573, 0.0836, 0.1236, 0.3353, 0.1432, 0.4669, 0.5128),
    2: (1.6453, 2.91344, None, 0.8438, 0.1461, 0.2107, 0.1856, 0.1055, 0.4093, 0.9968),
    3: (2.7085, 2.91481, None, 0.0801, 0.3631, 0.1393, 0.04, 0.1189, 0.8854, 1.1693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.15331e-01, 2.22733e-01, -1.43103e-01, 2.08479e-02),
    4: (0.0, -1.35636e-01, 2.19415e-01, -1.57394e-01, 1.68502e-02),
    15: (0.0, 7.41893e-02, -7.75996e-02, 0.0, 0.0),
    20: (0.0, -3.9663e-01, 3.54999e-01, -3.13787e+00, 7.09576e+00),
    22: (0.0, -2.98026e-01, 7.7688e-02, 0.0, 0.0),
    23: (0.0, -2.9443e-01, 7.0235e-02, 7.07732e-01, -1.57609e+00),
}  # fmt: skip


def rows(d6, d11, d13, d16, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (16.2286, 0.1002, (1.713, 53.9)),  # 1
        (1.2135, 0.4761, None),
        (-30.1797, 0.0801, (1.5176, 63.5)),
        (4.2254, 0.0356, None),
        (6.2692, 0.1424, (1.84666, 23.8)),  # 5
        (-53.1103, d6, None),
        (2.373, 0.1611, (1.8042, 46.5)),
        (-26.8247, 0.008, None),
        (1.3536, 0.0481, (1.68893, 31.2)),
        (0.8738, 0.429, (1.59282, 68.6)),  # 10
        (-6.1966, d11, None),
        (-4.3541, 0.0401, (1.71736, 29.5)),
        (20.7919, d13, None),
        (INF, 0.0825, None),  # 14: stop
        (-3.8149, 0.0401, (1.5176, 63.5)),  # 15
        (1.7944, d16, None),
        (1.1317, 0.0321, (1.80518, 25.5)),
        (0.7629, 0.2238, (1.59282, 68.6)),
        (-4.6008, 0.008, None),
        (2.3733, 0.0401, (1.5176, 63.5)),  # 20
        (3.1758, d21, None),
        (-72.2181, 0.0401, (1.80998, 40.9)),
        (1.3771, d23, None),
        (2.8856, 0.1367, (1.84666, 23.8)),
        (-88.3422, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9348125B2/embodiment-2")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

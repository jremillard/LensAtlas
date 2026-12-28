"""US8941925B2/table-13: zoom lens, 13 elements, 4.65 to 133.13 mm, f/3.5 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d25, d27
    1: (4.65, 3.5, 39.9, 0.5, 22.95, 4.226, 2.148, 3.0, 1.128988),
    2: (24.88, 5.4, 9.0, 19.754, 8.04, 5.42, 4.256, 9.606, 1.129133),
    3: (133.13, 6.3, 1.7, 33.346, 0.607, 2.229, 18.073, 5.117, 1.135086),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.053e-04, -1.724e-06, -2.256e-09, 0.0),
    7: (0.0, 2.196e-04, 4.016e-06, 2.814e-07, 0.0),
    15: (-1.0, -2.53e-04, -1.31e-05, -7.718e-07, -1.516e-07),
    16: (0.0, -2.137e-04, -4.987e-06, -3.406e-06, 0.0),
    22: (0.0, -4.112e-04, 1.721e-04, -1.367e-05, 3.495e-07),
    23: (0.0, -3.589e-04, 1.246e-04, -6.374e-06, 0.0),
    24: (0.0, -3.388e-04, -7.076e-06, -2.408e-07, -1.778e-08),
    25: (0.0, -4.836e-04, -5.767e-06, -6.39e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (49.763, 1.0, (1.834, 37.3)),  # 1
        (25.447, 4.07, (1.437, 95.1)),
        (-915.18, 0.1, None),
        (25.647, 3.115, (1.59282, 68.6)),
        (168.17, d5, None),  # 5
        (160.0, 0.7, (1.80139, 45.5)),
        (6.438, 2.565, None),
        (241.109, 0.96, (1.84666, 23.8)),
        (-68.089, 0.933, None),
        (-12.394, 0.6, (1.7725, 49.6)),  # 10
        (27.839, 0.05, None),
        (15.175, 1.494, (1.94594, 18)),
        (99.287, d13, None),
        (INF, 0.0, None),  # 14: stop
        (6.752, 2.559, (1.58913, 61.2)),  # 15
        (-18.432, 0.1, None),
        (23.74, 1.962, (1.59349, 67)),
        (-23.74, 0.5, (1.91082, 35.2)),
        (5.98, 0.618, None),
        (10.071, 1.827, (1.5168, 64.2)),  # 20
        (-9.336, d21, None),
        (-17.157, 0.9, (1.4971, 81.6)),
        (19.577, d23, None),
        (13.807, 1.79, (1.54358, 55.7)),
        (87.76, d25, None),  # 25
        (INF, 0.8, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8941925B2/table-13")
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

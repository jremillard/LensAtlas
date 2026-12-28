"""US11703669B2/example-8: zoom lens, 14 elements, 4.58 to 138.8 mm, f/2.06 to 4.64. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d11, d17, d24, d27
    1: (4.58, 2.06, 35.77, 0.73, 34.66, 8.97, 2.46),
    2: (35.8, 4.06, 5.27, 32.95, 5.35, 6.31, 14.02),
    3: (138.8, 4.64, 1.36, 44.1, 1.45, 17.7, 1.43),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    12: (58.6609, 6.11275e-06, -4.40214e-07, -3.30553e-09, 0.0, 0.0, 0.0, -1.00462e-16),
    19: (0.0439581, -8.18091e-05, -7.72839e-08, -4.17413e-09, 0.0, 0.0, 0.0, -1.03392e-15),
    20: (42.6112, 7.88559e-05, 6.09073e-07, 1.61937e-09, 0.0, 0.0, 0.0, -2.81668e-15),
    25: (6.24758, -1.29837e-04, -6.26602e-07, -5.42754e-08, 0.0, 0.0, 0.0, 2.97927e-14),
}  # fmt: skip


def rows(d11, d17, d24, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (249.384, 2.01, (1.90525, 35)),  # 1
        (60.403, 7.14, (1.497, 81.5)),
        (-161.211, 0.17, None),
        (52.305, 1.47, (1.95834, 17.5)),
        (57.699, 0.17, None),  # 5
        (48.416, 3.75, (1.497, 81.5)),
        (412.161, 0.17, None),
        (34.013, 1.34, (1.88278, 37.1)),
        (26.858, 0.17, None),
        (27.36, 3.88, (1.497, 81.5)),  # 10
        (71.107, d11, None),
        (66.743, 0.65, (1.95375, 32.3)),
        (7.581, 4.85, None),
        (-12.167, 0.6, (1.70064, 55.2)),
        (33.078, 0.2, None),  # 15
        (23.698, 2.16, (1.96272, 18.2)),
        (-48.167, d17, None),
        (INF, 1.52, None),  # 18: stop
        (10.082, 4.45, (1.53775, 74.7)),
        (-58.411, 1.06, None),  # 20
        (27.948, 2.68, (1.88413, 28.4)),
        (9.049, 0.49, None),
        (14.345, 1.72, (1.55787, 44.9)),
        (-317.043, d24, None),
        (18.212, 4.5, (1.55332, 71.7)),  # 25
        (-8.149, 4.41, (1.61314, 37.2)),
        (-28.273, d27, None),
        (INF, 1.05, (1.51633, 64.1)),
        (INF, 3.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11703669B2/example-8")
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

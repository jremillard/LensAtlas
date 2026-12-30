"""Zoom lens, 6 elements, 3.288 to 8.966 mm, f/2.88 to 5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d2, d7, d13
    1: (1.14167, 4.921, 0.457, 0.152),
    2: (1.51169, 1.971, 0.751, 2.783),
    3: (1.77229, 0.673, 1.387, 3.434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0047457, -0.000190865, -4.99066e-06, 3.62306e-07),
    2: (0.0, 0.00480252, -0.000131168, 0.000244871, -4.94571e-05),
    3: (0.0, -0.00343021, 0.000181093, -5.2713e-05, -1.36913e-05),
    4: (0.0, 0.00193611, 0.000212138, -0.00027016, 2.923e-05),
    6: (0.0, -0.0128537, -0.014509, 0.00962833, -0.00573414),
    7: (0.0, -0.01, -0.00482247, 0.00148349, -0.000713851),
    12: (0.0, -0.00443387, 5.52296e-05, -1.0967e-05, -1.12433e-06),
    13: (0.0, -0.00187455, -0.0001267, 9.86027e-06, -1.04734e-06),
}  # fmt: skip


def rows(d2, d7, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (39.692, 0.7, 1.74329),  # 1
        (2.6464, d2, None),
        (2.9569, 1.8157, 1.58912),
        (-11.1753, 0.8411, None),
        (INF, 0.479, None),  # 5
        (25.3599, 1.4623, 1.59201),
        (-2.73, d7, None),
        (-2.467, 0.6, 2.0017),
        (-5.6445, 0.8505, None),
        (-2.7456, 0.6, 2.0017),  # 10
        (-5.0974, 0.5894, None),
        (9.422, 1.7149, 1.81467),
        (-32.859, d13, None),
        (INF, 0.3, 1.5168),
        (INF, 0.3, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472125B2/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
lens = build(table, epd=epd, angle=48.841)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

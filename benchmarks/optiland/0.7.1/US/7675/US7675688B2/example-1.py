"""Zoom lens, 9 elements, 4.33 to 17.19 mm, f/2.62 to 6.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d15, d21
    1: (0.432996, 13.5732, 4.1073, 0.524052),
    2: (0.859994, 4.8967, 9.1468, 0.523942),
    3: (1.719, 0.5, 19.2847, 0.523845),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8634, 0.00041557, 8.7782e-06, -7.9464e-08, 3.9377e-09),
    7: (-0.5382, 2.392e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (20.7601, 1.0, 1.864),  # 1
        (4.7303, 4.05, None),
        (-42.403, 0.7, 1.603),
        (31.0, 0.1, None),
        (13.1113, 1.65, 1.84666),  # 5
        (83.9806, d6, None),
        (6.1158, 1.5, 1.80139),
        (314.7297, 0.6, None),
        (INF, -0.5, None),
        (5.3018, 1.8, 1.713),  # 10
        (-129.8364, 0.4, 2.0033),
        (3.6195, 0.45, None),
        (7.5387, 0.4, 1.883),
        (3.4988, 1.65, 1.51823),
        (-25.0532, d15, None),  # 15
        (19.3224, 1.65, 1.603),
        (-29.0728, 1.3736, None),
        (INF, 0.25, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7675688B2/example-1")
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=43.24)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

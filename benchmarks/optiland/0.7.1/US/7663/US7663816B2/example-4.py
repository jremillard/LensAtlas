"""Camera lens, 9 elements, 35.863 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d5, d9, d17
    1: (3.58629, 7.33876, 8.6685, 38.02747),
    2: (3.57577, 6.24871, 8.45049, 39.33553),
    3: (3.52661, 1.07866, 7.41648, 45.53958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (391.0348, -9.8206e-06, -6.0717e-09, 3.3023e-11),
}  # fmt: skip


def rows(d5, d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (254.9621, 2.0, 1.804),  # 1
        (36.2067, 10.25, None),
        (-397.1159, 15.85, 1.5168),
        (42.6798, 10.5, 1.816),
        (-107.3694, d5, None),  # 5
        (INF, 0.0, None),
        (43.7683, 10.3, 1.882997),
        (-62.1001, 2.0, 1.71736),
        (68.9057, d9, None),
        (INF, 6.0, None),  # 10
        (-28.852, 2.3, 1.84666),
        (116.7762, 2.0, None),
        (-316.315, 2.5, 1.7433),
        (-1000.0, 5.0, 1.7481),
        (-44.0819, 0.1, None),  # 15
        (325.3134, 7.85, 1.7481),
        (-32.4616, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7663816B2/example-4")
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
lens = build(table, epd=epd, angle=31.61)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

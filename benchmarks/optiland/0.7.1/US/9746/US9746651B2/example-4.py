"""US9746651B2/example-4: zoom lens, 18 elements, 1 to 31.005 mm, f/1.6 to 4.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18, d27, d29
    1: (1.0, 1.60118, 28.5605, 0.0533, 4.7896, 0.1927, 1.7408, 0.9702),
    2: (5.568, 3.6047, 5.8016, 3.5641, 0.8034, 0.6681, 2.2226, 0.4885),
    3: (31.005, 4.70504, 1.093, 4.6153, 0.2277, 0.1927, 0.1528, 2.5582),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 1.82423e-01, -2.00729e-01, 7.28126e-02),
    12: (0.0, 1.86271e-01, -2.11957e-01, 8.53905e-02),
    17: (0.0, 2.25659e-04, 5.10546e-05, -1.41906e-04),
    21: (0.0, 4.75226e-02, 0.0, 0.0),
    26: (0.0, 8.15082e-03, -1.36054e-03, 2.17125e-04),
    27: (0.0, 1.25417e-02, 8.97517e-04, 1.31919e-04),
}  # fmt: skip


def rows(d8, d16, d18, d27, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (14.1107, 0.2891, (1.80518, 25.5)),  # 1
        (8.0781, 0.0019, (1.56732, 42.8)),
        (8.0781, 1.3554, (1.437, 95.1)),
        (-37.9835, 0.0385, None),
        (7.3706, 0.877, (1.497, 81.6)),  # 5
        (39.3163, 0.0385, None),
        (5.017, 0.7192, (1.59282, 68.6)),
        (9.7649, d8, None),
        (4.2476, 0.1349, (2.001, 29.1)),
        (1.3758, 0.845, None),  # 10
        (-2.8612, 0.1156, (1.88202, 37.2)),
        (3.8508, 0.1609, None),
        (2.7437, 0.5743, (1.95906, 17.5)),
        (-5.2274, 0.0019, (1.56732, 42.8)),
        (-5.2274, 0.0964, (2.001, 29.1)),  # 15
        (34.6662, d16, None),
        (-34.0102, 0.2272, (1.9211, 22.4)),
        (-7.2946, d18, None),
        (INF, 1.7789, None),  # 19: stop
        (-39.7679, 0.5781, (1.4971, 81.6)),  # 20
        (-1.8008, 0.1356, None),
        (-1.9905, 0.5141, (2.001, 29.1)),
        (-18.7254, 0.0019, (1.56732, 42.8)),
        (-18.7254, 0.7902, (1.497, 81.6)),
        (-2.5696, 0.0385, None),  # 25
        (5.6344, 1.0096, (1.5425, 62.9)),
        (-2.5979, d27, None),
        (22.6016, 0.0964, (2.001, 29.1)),
        (1.9688, d29, None),
        (2.9679, 0.4349, (1.95375, 32.3)),  # 30
        (-9.4243, 0.1927, None),
        (INF, 0.2891, (1.5168, 64.2)),
        (INF, 0.7691, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9746651B2/example-4")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

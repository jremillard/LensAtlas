"""Zoom lens, 15 elements, 14 to 100 mm, f/3.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d20, d22, d25, d29
    1: (3.88889, 1.416, 20.604, 8.209, 3.68, 0.916, 1.076),
    2: (7.47951, 12.773, 9.508, 8.158, 3.732, 14.482, 1.056),
    3: (17.5439, 24.705, 1.97, 9.517, 2.373, 19.948, 0.991),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 9.1577e-07, -2.01406e-07, -4.84394e-09),
    11: (0.0, -5.00636e-05, -3.22182e-07, -6.52489e-09),
    16: (0.0, -3.91008e-05, -2.99751e-08, 2.32568e-09),
    17: (0.0, 2.48704e-05, 2.47912e-07, 1.66315e-09),
    21: (0.0, -7.22289e-05, -1.94517e-06, 0.0),
    22: (0.0, -6.45725e-05, -1.84095e-06, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d22, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (49.692, 1.8, 1.84666),  # 1
        (33.275, 6.163, 1.497),
        (338.133, 0.3, None),
        (33.43, 4.469, 1.6968),
        (121.392, d5, None),  # 5
        (900.526, 1.2, 1.91082),
        (9.533, 4.966, None),
        (376.111, 0.8, 1.7725),
        (28.891, 0.602, None),
        (28.693, 2.799, 1.84666),  # 10
        (-64.608, 1.0, None),
        (-39.469, 0.8, 1.83481),
        (26.388, 1.835, 1.84666),
        (INF, d14, None),
        (INF, 0.93, None),  # 15
        (10.722, 3.391, 1.73077),
        (-91.497, 2.011, None),
        (-107.198, 1.143, 1.90366),
        (7.485, 4.661, 1.497),
        (-31.084, d20, None),  # 20
        (33.824, 2.923, 1.58313),
        (-45.302, d22, None),
        (-68.702, 1.0, 1.8042),
        (61.291, 1.094, 1.78472),
        (75.683, d25, None),  # 25
        (7769.088, 1.159, 1.83481),
        (-331.545, 11.25, None),
        (INF, 4.2, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10007099B2/table-7")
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
lens = build(table, epd=epd, angle=37.686)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=16.12)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=6.173)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))

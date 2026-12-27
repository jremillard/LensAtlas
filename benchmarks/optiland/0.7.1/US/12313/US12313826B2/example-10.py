"""US12313826B2/example-10: zoom lens, 13 elements, 4.432 to 145.611 mm, f/3.57 to 7.43. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d29
    1: (4.432, 3.567, 42.5005, 0.278, 26.913, 2.982, 9.275, 0.39986),
    2: (10.612, 4.361, None, 10.454, 13.53, 8.797, 7.435, 0.399575),
    3: (145.611, 7.435, None, 39.97, 1.598, 15.299, 14.504, 0.399878),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-2.173, 4.612e-04, -1.72721e-06, 0.0),
    16: (0.0, 1.73828e-04, 8.92317e-07, -5.35697e-08),
    24: (1.877, -1.20577e-04, 2.62458e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (102.43988, 0.95, (1.801, 34.92)),  # 1
        (36.00812, 3.75, (1.497, 81.73)),
        (-149.2042, 0.1, None),
        (34.83218, 2.65, (1.603, 65.44)),
        (280.45373, d5, None),  # 5
        (60.18046, 0.5, (1.62731, 59.3)),
        (6.3055, 3.715, None),
        (-12.51258, 0.55, (1.90366, 31.31)),
        (30.14088, 0.1, None),
        (15.65323, 2.4, (1.92286, 20.88)),  # 10
        (-15.92321, 0.4, None),
        (-10.4799, 0.55, (1.8061, 40.97)),
        (-89.27818, d13, None),
        (INF, 0.7, None),  # 14: stop
        (7.22087, 2.2, (1.4971, 81.56)),  # 15
        (-25.69859, 0.1, None),
        (9.11323, 2.2, (1.53172, 48.78)),
        (75.26227, 0.4, (1.91082, 35.25)),
        (6.37325, 0.65, None),
        (14.90902, 1.7, (1.497, 81.73)),  # 20
        (-16.93987, d21, None),
        (18.44495, 0.6, (1.497, 81.73)),
        (6.77356, d23, None),
        (11.5, 2.2, (1.53113, 55.75)),
        (-35.52133, 0.6, None),  # 25
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.45, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12313826B2/example-10")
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

"""US10095011B2/table-5: zoom lens, 18 elements, 16.52 to 48.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d32
    1: (16.52, 2.9, 41.9, 2.861, 20.951, 7.37, 37.499367),
    2: (28.36, 2.9, 26.8, 16.28, 8.529, 3.084, 51.104983),
    3: (48.5, 2.9, 16.3, 30.92, 1.1, 0.84, 68.261197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.904e-05, -3.615e-08, 1.881e-10, -5.309e-13, 9.167e-16),
    18: (0.0, -1.221e-06, 1.415e-09, -1.562e-11, 5.307e-14, 0.0),
    27: (0.0, 2.695e-05, 2.487e-09, 6.51e-11, -1.108e-13, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (397.019, 1.5, (1.84666, 23.8)),  # 1
        (128.846, 4.968, (1.7725, 49.6)),
        (507.063, 0.15, None),
        (59.609, 4.803, (1.7725, 49.6)),
        (144.268, d5, None),  # 5
        (78.896, 0.3, (1.52972, 42.7)),
        (51.774, 1.2, (1.883, 40.8)),
        (15.984, 10.316, None),
        (-39.108, 1.0, (1.883, 40.8)),
        (71.025, 0.373, None),  # 10
        (47.578, 4.77, (1.65412, 39.7)),
        (-31.603, 1.857, None),
        (-18.783, 1.0, (1.72916, 54.7)),
        (99.397, 3.391, (1.84666, 23.8)),
        (-45.536, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (47.744, 5.072, (1.7725, 49.5)),
        (-61.457, 0.2, None),
        (43.491, 3.391, (1.497, 81.6)),
        (342.454, 2.88, None),  # 20
        (-37.052, 1.2, (1.883, 40.8)),
        (128.616, d22, None),
        (35.383, 6.519, (1.497, 81.6)),
        (-44.178, 2.299, None),
        (508.586, 2.5, (1.84666, 23.8)),  # 25
        (62.757, 0.641, (1.52972, 42.7)),
        (510.0, 2.176, None),
        (-61.318, 1.0, (1.90366, 31.3)),
        (86.905, 5.9, (1.497, 81.6)),
        (-36.674, 1.0, None),  # 30
        (-264.023, 3.537, (1.744, 44.8)),
        (-40.029, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-5")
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

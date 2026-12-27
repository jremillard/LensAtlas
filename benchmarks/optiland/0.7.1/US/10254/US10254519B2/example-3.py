"""US10254519B2/example-3: zoom lens, 19 elements, 116.39 to 175.13 mm, f/3.83 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d25, d30, d34
    1: (116.39, 3.83, 10.73, 30.403, 15.509, 38.518007),
    2: (175.13, 5.77, None, 2.199, 3.04, 79.189273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (-1.2596, -2.88791e-07, 5.11555e-10, 9.51239e-13, -4.65932e-15),
}  # fmt: skip


def rows(d25, d30, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 3.131, (1.7725, 49.62)),  # 1
        (-129.8581, 0.2, None),
        (159.2004, 5.581, (1.603, 65.44)),
        (-50.4624, 1.58, (1.84666, 23.78)),
        (-423.0263, 0.2, None),  # 5
        (55.7159, 3.9, (1.7725, 49.62)),
        (243.5757, 3.0, None),
        (-69.8452, 1.006, (1.603, 65.44)),
        (73.124, 1.682, None),
        (-827.3615, 3.653, (1.84666, 23.78)),  # 10
        (-55.8752, 0.2, None),
        (-201.3067, 1.0, (1.71999, 50.27)),
        (54.7447, 17.552, None),
        (INF, 7.816, None),  # 14: stop
        (626.2833, 3.492, (1.58913, 61.22)),  # 15
        (-60.5344, 0.225, None),
        (275.4572, 4.538, (1.60311, 60.69)),
        (-36.3111, 1.69, (1.85026, 32.35)),
        (-55.7777, 2.0, None),
        (-79.7866, 1.156, (1.804, 46.6)),  # 20
        (28.1558, 4.209, (1.84666, 23.78)),
        (113.8989, 1.972, None),
        (-73.0265, 3.127, (1.834, 37.18)),
        (-38.5145, 1.0, (1.66446, 35.87)),
        (136.159, d25, None),  # 25
        (58.3764, 5.0, (1.59255, 67.86)),
        (-196.518, 1.638, None),
        (160.7431, 13.067, (1.64, 60.2)),
        (-37.6541, 1.956, (1.84666, 23.78)),
        (-95.8035, d30, None),  # 30
        (-1973.3196, 7.846, (1.84666, 23.78)),
        (-46.2978, 2.03, None),
        (-40.3836, 1.338, (1.801, 34.92)),
        (62.1261, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10254519B2/example-3")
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

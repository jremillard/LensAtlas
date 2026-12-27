"""US9398201B2/embodiment-6: zoom lens, 18 elements, 14.56 to 211.202 mm, f/3.64 to 5.82. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d28, d30, d32, d34
    1: (14.56, 3.64006, 39.6409, 0.45, 32.119, 1.6, 7.4237, 0.45, 20.80232),
    2: (55.4539, 4.99211, None, 30.568, 8.1117, 5.9123, 7.5518, 11.4913, 20.803109),
    3: (211.2016, 5.8246, None, 59.4364, 1.0, 1.5856, 13.6542, 26.3664, 20.805455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 5.23312e-05, 9.21158e-08, -4.97643e-10, 4.53955e-12),
    24: (0.0, -1.55941e-05, 0.0, 0.0, 0.0),
    30: (0.0, -2.0463e-05, -8.36585e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d28, d30, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (100.106, 1.8, (1.72825, 28.3)),  # 1
        (61.7798, 6.8461, (1.437, 95.1)),
        (-325.5328, 0.2, None),
        (61.4978, 3.9367, (1.59282, 68.6)),
        (196.3863, d5, None),  # 5
        (47.4915, 1.0, (1.883, 40.8)),
        (14.7023, 7.3256, None),
        (-32.8741, 0.7, (1.8042, 46.5)),
        (63.1899, 0.2, None),
        (33.0196, 3.5546, (1.94595, 18)),  # 10
        (-58.9666, 2.1273, None),
        (-22.3794, 0.7, (1.90366, 31.3)),
        (-77.3002, d13, None),
        (INF, 1.5, None),  # 14: stop
        (17.1276, 1.3213, (1.92286, 20.9)),  # 15
        (23.2361, 1.1105, None),
        (135.0537, 0.8, (1.772, 50)),
        (69.7536, 0.2, None),
        (18.8029, 3.7769, (1.48749, 70.4)),
        (-34.7711, 0.2, None),  # 20
        (55.5433, 0.6, (1.80518, 25.5)),
        (11.8161, 2.263, (1.48749, 70.4)),
        (22.1511, 1.4539, None),
        (30.1106, 3.3144, (1.525, 70.3)),
        (-23.7461, 0.6, (1.51742, 52.1)),  # 25
        (-69.4158, 1.4303, None),
        (58.4451, 2.4627, (1.51823, 59)),
        (-25.8181, d28, None),
        (72.4141, 0.7, (1.525, 70.3)),
        (13.8805, d30, None),  # 30
        (-13.5529, 0.7, (1.59282, 68.6)),
        (-19.2053, d32, None),
        (-30.1017, 1.3314, (1.92286, 20.9)),
        (-23.6386, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9398201B2/embodiment-6")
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

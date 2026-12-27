"""US9417441B2/embodiment-2: zoom lens, 12 elements, 16 to 33.6 mm, f/2.05 to 2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d10, d13, d14, d16, d21, d26
    1: (15.9999, 2.05008, 26.8759, 24.9619, 10.0, 8.618, 2.6611, 10.9479, 0.5, 12.300675),
    2: (21.5998, 2.27405, None, 11.3489, 13.3417, 12.3995, 2.5497, 6.7581, 11.2909, 12.300627),
    3: (33.5997, 2.74866, None, 0.5055, 2.0, 18.3756, 2.5, 3.2837, 31.0241, 12.301375),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-0.402719, -1.4348e-04, -6.74481e-07, 1.98236e-08, -4.10397e-10, 5.30525e-12, -4.36793e-14, 2.16642e-16, -5.85102e-19, 6.38112e-22),
    4: (-0.744946, -1.63073e-04, -9.29959e-07, 3.83891e-08, -9.71057e-10, 1.55915e-11, -1.57997e-13, 9.7251e-16, -3.313e-18, 4.78029e-21),
    20: (0.0, -5.55036e-05, -3.06006e-07, 1.01989e-09, -2.97405e-11, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -4.33393e-05, -2.31202e-07, 3.26642e-10, -1.58192e-11, 2.7784e-14, -2.10121e-16, 1.81191e-30, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d10, d13, d14, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (87.5641, 1.2, (1.54814, 45.8)),  # 1
        (18.1751, 0.4, None),
        (10.9387, 2.0, (1.52996, 55.8)),
        (8.5939, 9.6494, None),
        (-28.8888, 1.0, (1.48749, 70.4)),  # 5
        (-260.1616, 0.6977, None),
        (74.3038, 3.3185, (1.834, 37.3)),
        (-106.1063, d8, None),
        (319.3837, 3.377, (1.48749, 70.4)),
        (-44.0394, d10, None),  # 10
        (31.2636, 0.6, (1.80518, 25.5)),
        (25.0391, 3.3766, (1.697, 48.5)),
        (311.6354, d13, None),
        (INF, d14, None),  # 14: stop
        (-34.1801, 0.7014, (1.65412, 39.7)),  # 15
        (112.4778, d16, None),
        (-28.756, 0.7, (1.834, 37.3)),
        (42.9885, 4.6196, (1.53775, 74.7)),
        (-16.7308, 0.15, None),
        (-166.5066, 4.1363, (1.4971, 81.6)),  # 20
        (-30.3355, d21, None),
        (27.0912, 6.0, (1.59349, 67)),
        (531.9952, 0.9415, None),
        (INF, 15.8, (1.5168, 64.2)),
        (INF, 0.65, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9417441B2/embodiment-2")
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

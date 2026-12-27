"""US12061324B2/example-1: zoom lens, 17 elements, 24.75 to 67.88 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21, d25, d27, d33
    1: (24.75, 2.918, 42.6815, 1.78, 19.285, 9.167, 5.179, 2.679, 6.344, 11.699613),
    2: (35.0, 2.919, None, 11.383, 9.934, 6.537, 7.338, 3.818, 6.725, 15.446198),
    3: (67.88, 2.919, None, 30.246, 2.013, 1.493, 19.018, 2.616, 2.168, 28.383611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 5.28e-06, -5.42e-09, 1.33e-11, -2.05e-14, 2.05e-17),
    15: (0.0, -4.56e-06, -1.4e-10, -8.81e-13, -8.43e-15, 0.0),
    27: (0.0, 1.1e-05, -2.36e-08, 1.43e-10, -5.03e-13, 7.52e-16),
    30: (0.0, -2.11e-06, -2.12e-08, 3.23e-11, -8.72e-14, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21, d25, d27, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (234.3873, 2.5, (1.84666, 23.8)),  # 1
        (109.518, 5.2, (1.755, 52.34)),
        (389.6852, 0.2, None),
        (59.0627, 5.7, (1.7725, 49.62)),
        (135.3649, d5, None),  # 5
        (218.442, 2.0, (1.74389, 49.53)),
        (18.6957, 9.658, None),
        (-59.6856, 1.3, (1.7725, 49.62)),
        (59.6856, 0.442, None),
        (39.2099, 6.4, (1.72825, 28.38)),  # 10
        (-48.6731, 1.933, None),
        (-26.4065, 1.3, (1.618, 63.34)),
        (-71.7612, d13, None),
        (INF, 1.712, None),  # 14: stop
        (71.8876, 2.5, (1.6937, 53.32)),  # 15
        (127.6411, 0.716, None),
        (38.7492, 5.9, (1.59319, 67.9)),
        (-105.4274, d18, None),
        (67.0276, 1.3, (1.738, 32.33)),
        (19.5126, 9.7, (1.49782, 82.57)),  # 20
        (-50.5609, d21, None),
        (-23.9237, 1.2, (1.72047, 34.71)),
        (-56.2081, 0.2, None),
        (103.1749, 5.9, (1.59349, 67)),
        (-33.0197, d25, None),  # 25
        (-70.6288, 3.5, (1.79189, 45.04)),
        (-38.2153, d27, None),
        (-44.7794, 3.0, (1.94595, 17.98)),
        (-32.3665, 0.2, None),
        (-90.7689, 1.5, (1.85207, 40.15)),  # 30
        (89.9174, 7.847, None),
        (-24.2067, 1.4, (1.6524, 55.27)),
        (-38.8348, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12061324B2/example-1")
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

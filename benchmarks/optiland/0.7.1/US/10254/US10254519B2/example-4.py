"""US10254519B2/example-4: zoom lens, 17 elements, 115.93 to 174.15 mm, f/3.8 to 5.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d13, d22, d27, d31
    1: (115.93, 3.8, 10.29, 24.949, 30.219, 15.815, 38.518636),
    2: (174.15, 5.71, None, 24.979, 2.532, 5.756, 76.263224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-1.0509, -1.50426e-07, 1.75966e-09, -1.52697e-11, 3.52037e-14),
}  # fmt: skip


def rows(d13, d22, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (6376.5923, 4.428, (1.72916, 54.61)),  # 1
        (-128.2117, 0.2, None),
        (102.7234, 9.148, (1.603, 65.44)),
        (-63.2808, 1.0, (1.80518, 25.45)),
        (744.5864, 0.2, None),  # 5
        (60.4723, 5.272, (1.744, 44.81)),
        (308.9542, 3.27, None),
        (-76.5992, 1.0, (1.64, 60.2)),
        (61.2952, 2.164, None),
        (4222.7376, 4.111, (1.84666, 23.78)),  # 10
        (-58.0587, 0.2, None),
        (-130.682, 1.0, (1.7725, 49.62)),
        (71.4489, d13, None),
        (261.5468, 3.751, (1.59319, 67.9)),
        (-63.3134, 0.755, None),  # 15
        (-77.7049, 4.739, (1.603, 65.44)),
        (-24.2435, 2.329, (1.85026, 32.35)),
        (-36.1636, 1.0, None),
        (INF, 3.401, None),  # 19: stop
        (-43.412, 3.116, (1.84666, 23.78)),  # 20
        (-26.6018, 1.0, (1.6779, 55.35)),
        (75.2323, d22, None),
        (55.1799, 5.0, (1.59255, 67.86)),
        (-270.1302, 2.293, None),
        (165.7491, 10.749, (1.63854, 55.34)),  # 25
        (-31.0516, 3.516, (1.84666, 23.78)),
        (-72.1497, d27, None),
        (-142.2048, 5.236, (1.80518, 25.45)),
        (-38.0134, 2.703, None),
        (-33.9659, 1.0, (1.8061, 40.97)),  # 30
        (88.2424, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10254519B2/example-4")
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

"""US8711489B2/example-1-2: zoom lens, 10 elements, 12.243 to 48.956 mm, f/3.64 to 6.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d14, d18
    1: (12.243, 3.64, 44.855, 6.6446, 30.0675, 3.8142, 6.8162),
    2: (24.463, 5.21, None, 9.3245, 12.3503, 7.9355, 17.732),
    3: (48.956, 6.48, None, 5.9114, 1.5559, 19.7513, 20.1237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1.2447, 2.0075e-05, -2.7611e-07, 2.4894e-10, 3.5331e-12, -9.3037e-15),
    4: (-1.0662, 2.1822e-05, -3.0982e-07, -1.7795e-09, 1.984e-11, -5.0306e-14),
    9: (0.0, -3.8287e-05, -4.3941e-08, 1.5034e-10, 1.3526e-11, 0.0),
    10: (0.0, 6.6094e-05, -2.9345e-08, -1.6201e-09, 3.6897e-11, 0.0),
    17: (-82.6051, 2.9743e-04, -7.3765e-06, 9.2595e-08, -8.7606e-10, 0.0),
    18: (-271.4873, 2.8604e-04, -6.8173e-06, 8.5146e-08, -7.3142e-10, 0.0),
}  # fmt: skip


def rows(d6, d8, d14, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (45.2207, 2.14, (1.7725, 49.6)),  # 1
        (16.3269, 5.12, None),
        (41.8793, 1.5, (1.58313, 59.38)),
        (14.4691, 3.85, None),
        (23.9939, 3.8, (1.8081, 22.76)),  # 5
        (103.8698, d6, None),
        (-24.8418, 1.2, (1.741, 52.64)),
        (-100.0, d8, None),
        (14.0498, 4.3, (1.58313, 59.38)),
        (-31.7996, 1.3, None),  # 10
        (INF, 1.9, None),  # 11: stop
        (179.0098, 1.0, (1.834, 37.16)),
        (10.8826, 5.0, (1.497, 81.54)),
        (-18.939, d14, None),
        (128.8505, 1.0, (1.83481, 42.71)),  # 15
        (15.2795, 1.58, None),
        (37.2148, 2.0, (1.53071, 55.69)),
        (57.5081, d18, None),
        (-75.0639, 2.48, (1.75211, 25.05)),
        (-23.7233, 11.1634, None),  # 20
        (INF, 4.08, (1.51633, 64.14)),
        (INF, 0.745, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8711489B2/example-1-2")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

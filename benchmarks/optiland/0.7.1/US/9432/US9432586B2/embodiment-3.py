"""US9432586B2/embodiment-3: zoom lens, 9 elements, 14.489 to 40.534 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4893, 3.64015, 39.9399, 20.7097, 1.7859, 7.848, 14.201314),
    2: (24.234, 5.20101, None, 8.6891, 4.334, 13.8209, 14.200727),
    3: (40.5336, 5.82495, None, 0.82, 8.4459, 21.028, 14.202431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -4.09917e-05, -1.37384e-08, -2.72166e-09, 2.63537e-12),
    7: (0.0, -9.44317e-06, 5.32721e-07, -2.84708e-08, 5.948e-10),
    8: (0.0, 3.89006e-05, 3.65226e-07, -3.27918e-08, 7.05471e-10),
    16: (0.0, 3.94023e-05, -9.77024e-07, 3.15441e-08, -8.42007e-10),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (187.3154, 0.8, (1.8045, 39.6)),  # 1
        (11.9066, 3.2994, None),
        (-330.8239, 0.6, (1.51633, 64.1)),
        (30.5151, 1.0, None),
        (23.3189, 2.0104, (1.84666, 23.8)),  # 5
        (106.6222, d6, None),
        (11.8824, 2.2586, (1.80998, 40.9)),
        (-99.769, 1.0225, None),
        (INF, 2.1283, None),  # 9: stop
        (-26.2812, 0.5, (1.8061, 33.3)),  # 10
        (7.9, 2.7748, (1.48749, 70.4)),
        (-16.1717, 1.0, None),
        (24.4337, 1.5, (1.618, 63.4)),
        (-75.8574, d14, None),
        (-251.3082, 0.5, (1.68893, 31.1)),  # 15
        (14.4688, d16, None),
        (127.5522, 3.1207, (1.76182, 26.6)),
        (-38.1335, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9432586B2/embodiment-3")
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

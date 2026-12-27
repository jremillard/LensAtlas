"""US8786958B2/embodiment-5: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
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
    1: (14.4901, 3.64067, 40.3603, 21.4201, 2.0147, 5.7042, 14.198511),
    2: (24.234, 5.61713, None, 8.256, 6.2365, 6.6412, 14.197946),
    3: (40.53, 5.82427, None, 0.6, 12.6188, 9.1835, 14.196707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.33157e-05, -2.79073e-06, 3.72462e-08, -3.06047e-10, 0.0, 0.0),
    4: (0.0, 3.22844e-05, -2.74529e-06, 3.20863e-08, -2.45826e-10, 0.0, 0.0),
    7: (0.0, -3.59794e-05, 1.1575e-06, -5.04598e-08, 6.27816e-10, 0.0, 0.0),
    8: (0.0, 3.61308e-05, 8.56856e-07, -4.4502e-08, 5.94417e-10, 0.0, 0.0),
    15: (0.0, 1e-04, -7.2819e-06, 1.4861e-07, 6.18095e-10, 0.0, 0.0),
    16: (0.0, 1.01967e-04, -6.31513e-06, 8.61795e-08, 1.00261e-09, 0.0, 0.0),
    17: (0.0, -5.84835e-05, 1.04307e-06, -1.21759e-08, 1.33404e-10, -1.39644e-12, 4.67445e-15),
    18: (0.0, -6.36928e-05, 5.52209e-07, -2.997e-09, 6.75449e-11, -1.1853e-12, 4.26784e-15),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (21.0981, 0.8, (1.91082, 35.2)),  # 1
        (9.8272, 5.7618, None),
        (-23.4974, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (29.7113, 1.4513, (1.94595, 18)),  # 5
        (85.2862, d6, None),
        (12.4255, 2.0568, (1.772, 50)),
        (-235.6479, 1.0, None),
        (INF, 2.2285, None),  # 9: stop
        (38.9274, 1.2812, (1.8061, 33.3)),  # 10
        (6.9431, 2.5691, (1.497, 81.6)),
        (-30.5564, 1.5, None),
        (48.3262, 1.2456, (1.53172, 48.8)),
        (-147.4925, d14, None),
        (-92.5169, 0.3, (1.81, 41)),  # 15
        (14.2117, d16, None),
        (32.8859, 3.3866, (1.81, 41)),
        (-82.4354, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8786958B2/embodiment-5")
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

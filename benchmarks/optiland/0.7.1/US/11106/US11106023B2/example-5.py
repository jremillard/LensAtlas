"""US11106023B2/example-5: zoom lens, 14 elements, 24.71 to 67.86 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d26
    1: (24.71, 4.0, 43.3, 2.0, 24.595, 4.555, 6.007, 18.04),
    2: (46.3, 4.16, None, 16.993, 8.932, 7.16, 3.402, 31.781),
    3: (67.86, 4.0, None, 31.289, 3.628, 9.062, 1.5, 39.888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.94041e-06, -1.27348e-08, 2.13014e-11, -1.37676e-14),
    5: (-1.0, 2.59781e-05, 6.01951e-08, -1.23842e-10, 2.09998e-13),
    11: (0.0, -1.43227e-05, 1.69157e-08, -3.97283e-10, 1.27743e-12),
    22: (0.0, 1.66914e-05, -1.21729e-08, -1.24851e-12, 9.57183e-15),
}  # fmt: skip


def rows(d3, d9, d18, d22, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (78.28661, 2.2, (1.94595, 18)),  # 1
        (55.12139, 7.465, (1.83481, 42.7)),
        (416.58751, d3, None),
        (600.0, 2.0, (1.7433, 49.3)),
        (14.79065, 9.268, None),  # 5
        (-80.0, 1.5, (1.49782, 82.6)),
        (112.11004, 0.15, None),
        (35.97822, 3.589, (2.00069, 25.5)),
        (115.26124, d9, None),
        (INF, 1.5, None),  # 10: stop
        (22.34807, 3.756, (1.61881, 63.9)),
        (215.30357, 4.534, None),
        (116.19602, 4.736, (1.618, 63.3)),
        (-16.99559, 1.0, (1.61266, 44.5)),
        (-42.70583, 0.15, None),  # 15
        (-3080.1083, 1.0, (1.83481, 42.7)),
        (14.42589, 4.664, (1.49782, 82.6)),
        (-73.51276, d18, None),
        (-32.33307, 1.0, (1.801, 34.9)),
        (-94.44385, 0.415, None),  # 20
        (34.51492, 5.5, (1.6935, 53.2)),
        (-39.28206, d22, None),
        (-146.73735, 1.5, (1.59319, 67.9)),
        (27.39699, 2.426, None),
        (58.23961, 2.594, (1.69895, 30.1)),  # 25
        (100.0, d26, None),
        (INF, 1.5, (1.5168, 64.1)),
        (INF, 0.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11106023B2/example-5")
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
    # From surface 26, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

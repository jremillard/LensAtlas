"""US10451858B2/table-3: zoom lens, 13 elements, 10.3 to 48.519 mm, f/3.53 to 5.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d20, d22, d24
    1: (10.3, 3.53, 39.75617, 1.80638, 18.74841, 5.83635, 1.5, 4.84649, 13.3009),
    2: (32.0, 5.0, None, 15.6357, 4.51318, 4.7397, 3.72584, 16.06454, 13.300702),
    3: (48.51858, 5.72, None, 22.37678, 2.11693, 5.51292, 3.97118, 21.58766, 13.30067),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.09316e-05, -8.10797e-07, 2.75349e-08, -4.70299e-10, 2.6288e-12),
    12: (0.0, -4.37334e-05, 3.04727e-07, -6.38106e-09, 0.0, 0.0),
    20: (0.0, 2.2874e-05, -3.19205e-07, -1.46715e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (270.7698, 1.6, (1.84666, 23.8)),  # 1
        (63.2289, 4.7857, (1.58913, 61.22)),
        (-180.7756, 0.1, None),
        (38.2772, 3.3872, (1.6968, 55.52)),
        (162.5542, d5, None),  # 5
        (222.4687, 0.9, (1.72916, 54.61)),
        (8.6817, 5.3065, None),
        (-19.5238, 0.9, (1.6968, 55.52)),
        (33.5766, 0.1038, None),
        (19.7682, 2.5354, (1.84666, 23.8)),  # 10
        (434.357, d11, None),
        (26.1871, 1.7281, (1.58887, 61.13)),
        (-76.6701, d13, None),
        (INF, 1.7051, None),  # 14: stop
        (16.6153, 0.9002, (1.834, 37.18)),  # 15
        (9.9827, 2.6157, (1.49782, 82.57)),
        (-36.7432, 1.5, None),
        (16.2913, 2.2592, (1.51823, 58.82)),
        (-17.2434, 0.9, (1.85108, 40.12)),
        (-31.3248, d20, None),  # 20
        (28.0868, 0.9, (1.90265, 35.72)),
        (9.2493, d22, None),
        (-37.3758, 2.2, (1.61772, 49.81)),
        (-18.1325, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10451858B2/table-3")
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

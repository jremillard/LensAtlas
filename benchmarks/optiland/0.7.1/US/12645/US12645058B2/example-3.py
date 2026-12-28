"""US12645058B2/example-3: zoom lens, 10 elements, 55.7 to 200 mm, f/5.1 to 7.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18
    1: (55.7, 5.1, 13.78, 17.43, 21.33, 7.98, 11.61, 26.82),
    2: (91.48, 7.24, 8.49, 32.81, 14.7, 4.47, 9.24, 39.34),
    3: (200.0, 7.24, 3.91, 59.57, 4.18, 2.08, 2.71, 58.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 4.11714e-05, 9.36576e-08, -3.25755e-09, 1.24523e-10, -1.30291e-12),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (43.69, 1.5, (1.91082, 35.2)),  # 1
        (32.306, 5.15, (1.497, 81.5)),
        (-1123.138, d3, None),
        (-55.824, 0.8, (1.7725, 49.6)),
        (14.566, 2.23, (2.0509, 26.9)),  # 5
        (27.14, d6, None),
        (INF, 0.38, None),  # 7: stop
        (18.758, 3.3, (1.48749, 70.2)),
        (-38.617, 2.78, None),
        (-18.849, 1.0, (1.84666, 23.9)),  # 10
        (-31.951, d11, None),
        (47.442, 3.39, (1.497, 81.5)),
        (-16.471, 1.17, None),
        (-15.881, 1.9, (1.5311, 55.9)),
        (-30.318, d15, None),  # 15
        (-109.418, 1.5, (1.89286, 20.4)),
        (-33.181, 0.7, (1.7725, 49.6)),
        (29.434, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12645058B2/example-3")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

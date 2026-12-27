"""US12461350B2/example-7: zoom lens, 17 elements, 24.719 to 116.376 mm, f/4.02 to 3.93. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d31
    1: (24.719, 4.021, 43.2175, 1.5, 24.282, 2.794, 13.774, 31.982154),
    2: (49.998, 4.002, None, 18.887, 10.191, 9.964, 6.61, 42.521515),
    3: (116.376, 3.926, None, 47.293, 1.5, 14.559, 2.0, 53.982648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.24e-06, -1.15e-08, 3.02e-11, -8.79e-14),
    13: (0.0, -1.43e-05, -1.33e-08, -5.1e-11, 0.0),
    27: (0.0, -1.47e-05, 1.13e-08, -2.76e-11, 4.12e-14),
}  # fmt: skip


def rows(d5, d13, d21, d26, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (283.5229, 1.2, (1.92977, 22.73)),  # 1
        (119.3566, 7.614, (1.62731, 59.3)),
        (-306.6234, 0.1, None),
        (58.2419, 5.694, (1.68348, 54.8)),
        (112.1247, d5, None),  # 5
        (61.1639, 1.05, (1.95375, 32.33)),
        (16.7682, 6.528, None),
        (-48.0056, 1.2, (1.63405, 48.62)),
        (36.1607, 0.072, None),
        (37.5381, 6.174, (1.83903, 22.53)),  # 10
        (-39.8053, 0.669, None),
        (-28.1171, 1.2, (1.63986, 47.96)),
        (-1914.8873, d13, None),
        (41.4516, 3.732, (1.61902, 50.46)),
        (-97.1656, 0.1, None),  # 15
        (INF, 0.1, None),  # 16: stop
        (38.226, 1.2, (1.93576, 24.59)),
        (18.3463, 5.602, (1.49832, 82.3)),
        (-204.0101, 0.1, None),
        (49.2905, 3.065, (1.60827, 51.93)),  # 20
        (-274.5974, d21, None),
        (-35.1525, 3.773, (1.92286, 20.88)),
        (-18.1573, 1.2, (1.68125, 44.03)),
        (-141.1201, 2.206, None),
        (-61.1886, 1.2, (1.69645, 42.85)),  # 25
        (410.7714, d26, None),
        (119.4429, 5.772, (1.49782, 82.57)),
        (-24.7394, 0.1, None),
        (77.722, 7.049, (1.69374, 43.05)),
        (-23.5357, 6.167, (1.89452, 29.31)),  # 30
        (91.795, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461350B2/example-7")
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

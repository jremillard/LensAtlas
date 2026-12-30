"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d7, d12, d16, d21
    1: (5.13889, 29.64512, 4.62345, 13.98949, 38.007847),
    2: (7.66667, 8.34493, 9.94, 8.67294, 53.460224),
    3: (9.05085, 0.69999, 13.85545, 4.75748, 72.767487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.0538, 3.2841e-05, -4.8812e-08, 8.7157e-11, -8.7141e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (369.9545, 1.8, 1.5168),  # 1
        (20.5384, 0.15, 1.55389),
        (17.2149, 14.99912, None),
        (116.4929, 1.2, 1.5168),
        (19.4742, 1.4157, None),  # 5
        (20.6825, 3.0, 1.72825),
        (34.9223, d7, None),
        (27.5244, 1.0, 1.805181),
        (15.2997, 3.6, 1.51742),
        (-211.5224, 0.2, None),  # 10
        (24.4994, 2.0, 1.5168),
        (-349.4927, d12, None),
        (INF, 1.0, None),
        (-45.1847, 2.5, 1.85026),
        (-12.6153, 1.0, 1.772499),  # 15
        (60.8382, d16, None),
        (-458.9291, 2.5, 1.49782),
        (-25.0881, 0.1, None),
        (59.5878, 5.8, 1.518601),
        (-16.3083, 1.0, 1.800999),  # 20
        (-59.4555, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8144403B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""US8760771B2/example-3: zoom lens, 15 elements, 18.59 to 131 mm, f/3.51 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17, d26, d28
    1: (18.59, 3.51, 36.31, 1.0, 7.85, 2.91, 23.69, 6.47, 35.699386),
    2: (50.0, 4.71, 15.28, 22.0, 6.05, 4.71, 7.04, 2.94, 55.359732),
    3: (131.0, 5.88, 5.95, 40.44, 1.52, 9.25, 1.05, 1.55, 72.697723),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, -3.32763e-05, 7.41615e-08, -3.14564e-09, 4.14055e-11, -2.46577e-13),
}  # fmt: skip


def rows(d6, d13, d15, d17, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.5, None),  # 1
        (136.714, 1.9, (1.84666, 23.8)),
        (61.723, 8.41, (1.497, 81.5)),
        (-712.008, 0.15, None),
        (55.292, 6.38, (1.7725, 49.6)),  # 5
        (218.242, d6, None),
        (239.607, 1.45, (1.83481, 42.7)),
        (14.432, 7.38, None),
        (-44.308, 1.2, (1.7725, 49.6)),
        (71.255, 0.15, None),  # 10
        (30.488, 5.77, (1.84666, 23.8)),
        (-48.245, 1.1, (1.83481, 42.7)),
        (105.391, d13, None),
        (114.988, 2.94, (1.83481, 42.7)),
        (-38.856, d15, None),  # 15
        (-42.545, 0.7, (1.8061, 40.9)),
        (104.476, d17, None),
        (20.554, 3.7, (1.53996, 59.5)),
        (-92.362, 1.18, None),
        (INF, 3.3, None),  # 20: stop
        (25.9, 4.34, (1.48749, 70.2)),
        (-21.604, 0.75, (1.84666, 23.8)),
        (-213.343, 3.09, None),
        (-46.278, 0.7, (1.762, 40.1)),
        (19.9, 2.11, (1.84666, 23.8)),  # 25
        (52.323, d26, None),
        (114.978, 3.14, (1.58313, 59.4)),
        (-31.788, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8760771B2/example-3")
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

"""US8625204B2/example-3: zoom lens, 8 elements, 4.39 to 41.7 mm, f/2.97 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (4.39, 2.97, 37.19, 0.7, 15.24, 3.65, 3.16),
    2: (10.03, 4.0, 21.12, 4.69, 5.46, 5.48, 6.5),
    3: (41.7, 6.08, 5.31, 23.68, 0.68, 18.94, 5.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (165.312, 1.43783e-04, 3.47224e-06, -2.0788e-07, 1.97588e-09),
    5: (-0.287386, 3.90291e-04, 1.67461e-05, 5.8163e-07, -2.54468e-08),
    11: (-0.105698, -7.23727e-04, 6.17574e-05, -1.38176e-05, 1.89643e-06),
    12: (-46.8533, 4.0389e-04, 1.12883e-04, -1.86634e-05, 2.74382e-06),
    16: (-2.22524, 3.24893e-04, -4.15533e-06, -2.09679e-06, 1.59232e-07),
    17: (-3.78909, 1.8504e-04, 1.07268e-05, -4.24845e-06, 2.54174e-07),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (23.181, 0.7, (2.14352, 17.8)),  # 1
        (20.208, 3.0, (1.6516, 58.5)),
        (124.032, d3, None),
        (101.445, 0.7, (1.85135, 40.1)),
        (6.376, 3.21, None),  # 5
        (-20.647, 0.55, (1.61766, 57.9)),
        (17.962, 0.15, None),
        (12.49, 1.17, (1.94595, 18)),
        (44.187, d9, None),
        (INF, 0.0, None),  # 10: stop
        (4.42, 1.58, (1.60801, 63.6)),
        (-43.444, 0.25, None),
        (4.964, 0.55, (1.94595, 18)),
        (3.34, 0.73, None),
        (INF, d15, None),  # 15
        (10.357, 1.28, (1.55332, 71.7)),
        (35.807, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 2.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8625204B2/example-3")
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

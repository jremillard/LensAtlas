"""US10761305B2/data-2: zoom lens, 13 elements, 9.06 to 42.5 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d12, d18, d21, d23, d25
    1: (9.06, 1.85, 35.52, 0.3, 11.22, 5.52, 3.18, 0.89, 3.76, 4.58),
    2: (19.98, 2.5, 20.96, 7.15, 2.94, 3.36, 1.42, 4.23, 3.24, 10.07),
    3: (42.5, 2.88, 10.52, 15.05, 0.7, 1.2, 1.2, 9.14, 7.74, 7.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 7.75867e-06, 1.03138e-06, -3.15169e-08, 5.7378e-10),
    13: (0.0, -4.68525e-05, 1.15717e-07, 0.0, 0.0),
    14: (0.0, 4.23102e-05, 4.09057e-10, 2.49087e-09, -1.77132e-11),
    24: (0.0, -1.40091e-05, 2.07206e-07, -7.68794e-10, 1.07827e-14),
}  # fmt: skip


def rows(d3, d11, d12, d18, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (28.21, 0.8, (1.94595, 18)),  # 1
        (21.256, 3.83, (1.8042, 46.5)),
        (150.202, d3, None),
        (63.578, 0.7, (1.88202, 37.2)),
        (9.748, 4.42, None),  # 5
        (-37.766, 0.4, (1.88202, 37.2)),
        (22.94, 0.1, None),
        (20.324, 1.8, (1.95906, 17.5)),
        (-68.337, 0.91, None),
        (-16.009, 0.4, (1.7725, 49.6)),  # 10
        (-40.867, d11, None),
        (INF, d12, None),  # 12: stop
        (14.347, 3.82, (1.71505, 54.7)),
        (-31.882, 0.1, None),
        (13.881, 3.03, (1.7725, 49.6)),  # 15
        (-99.86, 0.4, (1.85478, 24.8)),
        (10.916, 3.69, None),
        (INF, d18, None),
        (28.578, 4.68, (1.59522, 67.7)),
        (-7.281, 0.4, (1.72916, 54.7)),  # 20
        (-21.269, d21, None),
        (-12.81, 0.4, (1.72916, 54.7)),
        (-52.805, d23, None),
        (25.826, 2.18, (1.85135, 40.1)),
        (989.614, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10761305B2/data-2")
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

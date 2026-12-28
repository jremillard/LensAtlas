"""US9798123B2/table-1: zoom lens, 16 elements, 28.73 to 103.98 mm, f/3.6 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (28.73, 3.6, 38.2, 2.961, 17.457, 1.947, 8.417, 48.219627),
    2: (55.09, 4.4, 21.0, 17.633, 8.13, 6.201, 4.163, 60.218687),
    3: (103.98, 5.3, 11.5, 31.16, 1.5, 8.864, 1.5, 73.824256),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.139e-05, -3.323e-09, -6.156e-11, 3.902e-13),
    24: (0.0, -2.058e-05, 4.184e-09, 1.615e-10, 1.248e-13),
    25: (0.0, 1.129e-05, -8.716e-10, -7.529e-11, 1.145e-12),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (355.144, 1.8, (1.84666, 23.8)),  # 1
        (82.785, 5.75, (1.816, 46.6)),
        (-912.971, 0.1, None),
        (45.198, 4.91, (1.72916, 54.7)),
        (94.377, d5, None),  # 5
        (127.598, 0.32, (1.52972, 42.7)),
        (127.598, 1.0, (1.883, 40.8)),
        (15.52, 5.14, None),
        (-53.138, 0.82, (1.816, 46.6)),
        (37.247, 1.49, None),  # 10
        (31.356, 4.96, (1.72825, 28.5)),
        (-25.086, 0.36, None),
        (-21.184, 0.98, (1.816, 46.6)),
        (-69.048, d14, None),
        (INF, 2.38, None),  # 15: stop
        (31.375, 3.88, (1.72916, 54.7)),
        (-331.437, 0.1, None),
        (36.614, 1.0, (1.64769, 33.8)),
        (12.621, 6.1, (1.497, 81.6)),
        (-114.657, d20, None),  # 20
        (-42.888, 0.8, (1.72916, 54.7)),
        (24.73, 2.1, (1.84666, 23.8)),
        (125.393, d23, None),
        (45.69, 5.8, (1.51633, 64.1)),
        (-22.967, 0.1, None),  # 25
        (-162.958, 1.0, (1.8061, 33.3)),
        (16.669, 6.14, (1.72916, 54.7)),
        (123.804, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798123B2/table-1")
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

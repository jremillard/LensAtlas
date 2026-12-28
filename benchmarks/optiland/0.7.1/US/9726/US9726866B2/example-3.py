"""US9726866B2/example-3: zoom lens, 13 elements, 3.94 to 87.68 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d22, d25, d27
    1: (3.94, 1.85, 34.97, 0.66, 34.24, 4.56, 10.48, 6.64, 0.997062),
    2: (38.76, 2.68, 4.06, 28.95, 5.95, 3.17, 4.62, 13.9, 0.998387),
    3: (87.68, 2.88, 1.8, 33.27, 1.64, 3.11, 10.25, 8.33, 0.97203),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-0.450803, -1.33946e-05, -2.84777e-07),
    21: (-1.31826, 2.06647e-05, 1.32008e-06),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (80.533, 1.63, (1.8061, 33.3)),  # 1
        (35.312, 6.55, (1.437, 95.1)),
        (-731.128, 0.16, None),
        (66.197, 2.31, (1.497, 81.5)),
        (239.131, 0.17, None),  # 5
        (31.288, 4.12, (1.59522, 67.7)),
        (188.277, d7, None),
        (117.072, 0.62, (1.883, 40.8)),
        (7.241, 3.2, None),
        (-348.351, 0.6, (2.00069, 25.5)),  # 10
        (78.155, 1.12, None),
        (-18.328, 0.6, (1.91082, 35.3)),
        (35.258, 0.17, None),
        (22.32, 1.92, (2.10205, 16.8)),
        (-63.226, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (9.731, 3.37, (1.58313, 59.4)),
        (-72.681, 2.96, None),
        (526.078, 0.6, (1.8061, 33.3)),
        (8.789, 0.85, None),  # 20
        (11.845, 2.14, (1.55332, 71.7)),
        (-62.598, d22, None),
        (15.631, 3.15, (1.59522, 67.7)),
        (-12.878, 0.6, (1.90366, 31.3)),
        (-27.059, d25, None),  # 25
        (INF, 1.97, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9726866B2/example-3")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

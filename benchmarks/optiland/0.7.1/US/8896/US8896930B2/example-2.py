"""US8896930B2/example-2: zoom lens, 12 elements, 3.99 to 55.68 mm, f/1.85 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d17
    1: (3.99, 1.85, 29.42, 0.7, 24.34, 4.86, 1.48),
    2: (33.8, 2.9, 3.81, 20.8, 4.24, 2.5, 3.84),
    3: (55.68, 3.3, 2.31, 23.54, 1.5, 4.73, 1.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.84777, -3.23296e-05, 1.50941e-06, -6.12486e-08, 1.44897e-09),
    14: (0.0, 6.55147e-05, 5.16504e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d17):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (42.566, 1.0, (1.84666, 23.9)),  # 1
        (24.189, 4.73, (1.60311, 60.6)),
        (523.227, 0.18, None),
        (23.631, 3.22, (1.6968, 55.5)),
        (63.993, d5, None),  # 5
        (47.618, 0.65, (1.883, 40.8)),
        (5.763, 2.78, None),
        (-21.692, 0.6, (1.804, 46.6)),
        (17.32, 0.56, None),
        (12.571, 1.6, (1.92286, 18.9)),  # 10
        (89.965, d11, None),
        (INF, 1.3, None),  # 12: stop
        (15.147, 1.98, (1.58313, 59.4)),
        (-29.825, d14, None),
        (12.201, 0.6, (1.80518, 25.4)),  # 15
        (5.62, 2.91, (1.60311, 60.6)),
        (-19.65, d17, None),
        (-61.55, 1.2, (1.76182, 26.5)),
        (-9.573, 0.7, (1.60342, 38)),
        (6.103, 1.78, None),  # 20
        (8.206, 1.59, (1.48749, 70.2)),
        (-33.399, 3.38, None),
        (INF, 2.4, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8896930B2/example-2")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

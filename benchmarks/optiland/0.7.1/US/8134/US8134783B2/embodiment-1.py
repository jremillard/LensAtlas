"""US8134783B2/embodiment-1: zoom lens, 11 elements, 4.25 to 62.97 mm, f/1.85 to 3.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.25, 1.85, 27.88, 0.65, 19.58, 6.14, 6.77),
    2: (22.44, 2.76, 5.73, 14.91, 5.32, 2.25, 10.67),
    3: (62.97, 3.09, 2.05, 19.41, 0.82, 8.59, 4.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.885802, 3.56682e-05, -3.42001e-07, 5.21683e-09),
    17: (-0.0329557, -2.10744e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (43.859, 1.15, (1.84666, 26.8)),  # 1
        (20.643, 4.65, (1.603, 65.4)),
        (-520.777, 0.2, None),
        (19.644, 3.31, (1.6968, 55.5)),
        (61.808, d5, None),  # 5
        (48.145, 0.6, (1.883, 40.8)),
        (5.099, 2.3, None),
        (-22.405, 0.6, (1.7725, 49.6)),
        (12.593, 0.5, None),
        (10.103, 1.47, (1.92286, 18.9)),  # 10
        (50.485, d11, None),
        (10.014, 2.51, (1.58313, 59.4)),
        (-156.394, 1.4, None),
        (INF, 2.3, None),  # 14: stop
        (35.107, 0.6, (1.84666, 23.8)),  # 15
        (9.989, 0.15, None),
        (11.008, 1.85, (1.58313, 59.4)),
        (-94.159, d18, None),
        (15.838, 1.73, (1.804, 46.6)),
        (-18.707, 0.55, (1.92286, 18.9)),  # 20
        (-54.476, d21, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8134783B2/embodiment-1")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

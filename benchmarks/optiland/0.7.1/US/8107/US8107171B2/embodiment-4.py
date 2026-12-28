"""US8107171B2/embodiment-4: zoom lens, 12 elements, 5.08 to 68.26 mm, f/2.94 to 6.09. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.08, 2.94, 37.8, 0.88, 15.81, 0.9, 0.97, 8.44),
    2: (23.62, 5.0, 9.28, 10.88, 2.19, 1.55, 1.31, 19.95),
    3: (68.26, 6.09, 3.22, 22.39, 0.72, 2.01, 25.09, 9.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.02378, 6.84596e-04, 1.5586e-05, -2.66856e-07, 2.3745e-08),
    12: (-2.08649, 2.15383e-04, -6.03047e-06, 2.3529e-06, -1.40192e-07),
    13: (110.745, 1.77179e-04, -2.7239e-06, 2.26783e-06, -1.31392e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (47.583, 0.9, (1.84666, 23.9)),  # 1
        (28.322, 2.5, (1.497, 81.5)),
        (729.82, 0.2, None),
        (26.701, 1.95, (1.6968, 55.5)),
        (146.721, d5, None),  # 5
        (-467.408, 1.03, (1.85135, 40.1)),
        (5.837, 2.39, None),
        (-28.474, 0.6, (1.804, 46.6)),
        (18.155, 0.2, None),
        (10.617, 1.4, (1.94595, 18)),  # 10
        (44.585, d11, None),
        (7.918, 1.4, (1.58313, 59.4)),
        (-77.474, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (14.846, 0.6, (1.94595, 18)),  # 15
        (7.926, 0.44, None),
        (31.075, 1.45, (1.60311, 60.6)),
        (-9.535, d18, None),
        (-20.11, 0.5, (1.497, 81.5)),
        (31.122, d20, None),  # 20
        (17.648, 2.0, (1.6968, 55.5)),
        (-45.634, 0.6, (1.72825, 28.5)),
        (468.233, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8107171B2/embodiment-4")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

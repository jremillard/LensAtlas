"""US8649106B2/embodiment-2: zoom lens, 10 elements, 5.14 to 58.22 mm, f/2.66 to 5.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d18, d20
    1: (5.14, 2.66, 40.08, 0.8, 29.84, 2.84, 2.79, 5.19),
    2: (28.8, 4.34, None, 18.17, 2.81, 5.26, 4.71, 15.6),
    3: (43.81, 4.89, None, 25.32, 1.47, 6.82, 12.38, 11.19),
    4: (58.22, 5.6, None, 28.49, 1.23, 7.4, 18.94, 5.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.377863, -6.45163e-05, 2.0453e-07, -1.44231e-08, 2.62605e-10),
    12: (0.590971, 1.74131e-04, -9.43102e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (43.218, 3.11, (1.7725, 49.6)),  # 1
        (-65.629, 1.0, (1.84666, 23.8)),
        (-2530.897, d3, None),
        (-2443.275, 0.9, (1.883, 40.8)),
        (8.57, 4.13, None),  # 5
        (-18.253, 0.8, (1.7725, 49.6)),
        (133.25, 0.4, None),
        (27.389, 1.79, (1.92286, 18.9)),
        (-97.612, d9, None),
        (INF, 1.1, None),  # 10: stop
        (8.32, 2.67, (1.58313, 59.4)),
        (-40.347, 1.81, None),
        (27.061, 0.7, (1.80518, 25.4)),
        (7.543, 0.52, None),
        (11.113, 2.65, (1.48749, 70.2)),  # 15
        (-14.108, d16, None),
        (-44.894, 0.7, (1.48749, 70.2)),
        (10.778, d18, None),
        (13.817, 2.05, (1.48749, 70.2)),
        (-401.06, d20, None),  # 20
        (INF, 0.8, (1.49831, 65.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8649106B2/embodiment-2")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

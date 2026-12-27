"""US8649106B2/embodiment-3: zoom lens, 11 elements, 4.41 to 65.06 mm, f/2.42 to 5.6. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17, d19, d22
    1: (4.41, 2.42, 44.84, 0.8, 21.32, 10.06, 2.82, 2.58, 4.99),
    2: (16.02, 3.32, None, 17.58, 3.77, 4.32, 4.47, 2.66, 11.11),
    3: (32.38, 4.32, None, 25.28, 1.41, 0.6, 6.35, 4.8, 16.03),
    4: (65.06, 5.6, None, 36.17, 1.16, 0.36, 7.91, 21.97, 4.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.120708, -7.74415e-06, 0.0, 0.0, 0.0),
    12: (-0.324251, -6.10573e-05, 7.82703e-08, -1.44231e-08, 2.62605e-10),
    13: (0.590971, 1.41351e-04, -8.11089e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (44.923, 2.74, (1.843, 53.9)),  # 1
        (-337.606, 1.0, (1.94595, 18)),
        (272.901, d3, None),
        (154.746, 0.9, (1.85135, 40.1)),
        (7.76, 5.11, None),  # 5
        (-20.423, 0.8, (1.883, 40.8)),
        (58.169, 0.4, None),
        (26.569, 2.11, (1.92286, 18.9)),
        (-62.088, d9, None),
        (INF, d10, None),  # 10: stop
        (INF, 0.5, None),
        (8.524, 2.63, (1.58313, 59.4)),
        (-72.381, 1.8, None),
        (23.478, 0.7, (1.80518, 25.4)),
        (7.651, 0.33, None),  # 15
        (10.417, 2.49, (1.48749, 70.2)),
        (-16.711, d17, None),
        (54.045, 0.7, (1.48749, 70.2)),
        (9.294, d19, None),
        (12.782, 2.07, (1.497, 81.5)),  # 20
        (-161.745, 0.7, (1.72825, 28.5)),
        (178.244, d22, None),
        (INF, 0.8, (1.49831, 65.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8649106B2/embodiment-3")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

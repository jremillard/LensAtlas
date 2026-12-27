"""US8031410B2/example-2: zoom lens, 6 elements, 5 to 21.74 mm, f/2.91 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (5.0, 2.91, 39.835, 19.0, 6.66, 2.11),
    2: (11.5, 4.12, None, 5.82, 6.97, 7.46),
    3: (21.74, 6.0, None, 0.97, 7.82, 15.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.51426e-04, 3.64633e-05, -8.44796e-07, 5.69497e-09),
    2: (0.0, -1.10927e-03, 3.9969e-05, 8.63183e-07, -6.28724e-08),
    3: (0.0, -7.22676e-04, 7.30897e-06, -1.56744e-07, -6.40406e-09),
    4: (0.0, -6.53589e-04, 3.99974e-06, -1.88627e-07, -4.8697e-09),
    6: (-0.345, -3.22516e-04, 2.22027e-06, 1.08211e-07, 0.0),
    9: (11.771, 1.00828e-03, 3.77184e-05, -1.37351e-06, 3.89816e-07),
    10: (-0.399, -1.07359e-03, -8.5442e-05, 1.62897e-06, -1.00663e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-500.0, 0.7, (1.85135, 40.1)),  # 1
        (5.86, 1.9, None),
        (13.76, 1.73, (2.1022, 16.8)),
        (33.656, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.825, 2.4, (1.51633, 64.14)),
        (15.418, 0.5, (1.90366, 31.32)),
        (4.413, 2.15, (1.60738, 56.81)),
        (-13.268, d9, None),
        (-3.4, 1.0, (1.497, 81.54)),  # 10
        (-4.386, d11, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8031410B2/example-2")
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

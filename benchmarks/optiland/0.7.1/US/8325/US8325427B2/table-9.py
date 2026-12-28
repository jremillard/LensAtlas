"""US8325427B2/table-9: zoom lens, 7 elements, 3.5 to 11.2 mm, f/1.9 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d16
    1: (3.5, 1.9, 62.8, 10.571, 8.843, 3.221326),
    2: (6.3, 2.3, 31.4, 2.173, 5.991, 6.073797),
    3: (11.2, 3.8, 17.4, 1.012, 0.999, 11.066248),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.301, -3.989e-05, 4.775e-07, 4.889e-09, -1.621e-10, -1.106e-11),
    8: (-0.649, 1.04e-04, 2.872e-05, -1.275e-06, 5.313e-08, 3.757e-09),
    9: (2.519, 2.075e-04, 1.712e-05, 9.875e-07, -1.187e-07, 1.011e-08),
    13: (0.231, -3.215e-04, -4.854e-05, 2.656e-06, -2.312e-09, -7.586e-09),
    14: (33.634, 3.157e-04, -2.655e-05, 5.209e-06, -6.593e-07, 2.596e-08),
}  # fmt: skip


def rows(d6, d7, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (26.365, 1.0, (1.834, 42.6)),  # 1
        (7.4, 4.365, None),
        (-28.901, 0.9, (1.7725, 49.6)),
        (11.43, 0.211, None),
        (10.552, 2.545, (1.80518, 25.5)),  # 5
        (157.222, d6, None),
        (INF, d7, None),  # 7: stop
        (11.659, 1.737, (1.65, 60.7)),
        (-45.0, 0.1, None),
        (5.83, 2.796, (1.54072, 47.2)),  # 10
        (-67.695, 2.356, (1.84666, 23.8)),
        (4.774, 1.393, None),
        (7.3, 3.0, (1.61845, 49.5)),
        (-34.774, 1.26, None),
        (INF, 1.0, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325427B2/table-9")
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

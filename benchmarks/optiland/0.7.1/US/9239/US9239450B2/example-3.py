"""US9239450B2/example-3: zoom lens, 10 elements, 2.15 to 41.33 mm, f/1.85 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d20
    1: (2.15, 1.85, 35.81, 0.65, 21.29, 5.32, 5.32),
    2: (4.14, 2.39, 17.18, 7.51, 14.44, 4.28, 6.36),
    3: (41.33, 3.4, 1.59, 20.24, 1.7, 4.17, 6.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-5.11436, 2.9201e-04, -4.95346e-06, -4.82938e-08, 0.0),
    16: (-0.464721, 1.40584e-04, -1.28735e-05, 2.44096e-06, -1.10622e-07),
    17: (-14.6136, 2.72469e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (46.043, 1.0, (1.84666, 23.9)),  # 1
        (20.457, 0.0, None),
        (20.457, 3.4, (1.60311, 60.6)),
        (-408.794, 0.2, None),
        (20.317, 1.85, (1.804, 46.6)),  # 5
        (62.895, d6, None),
        (121.383, 0.5, (1.883, 40.8)),
        (4.776, 2.3, None),
        (-14.967, 0.5, (1.804, 46.6)),
        (10.483, 0.46, None),  # 10
        (9.625, 1.42, (1.92286, 18.9)),
        (104.343, d12, None),
        (INF, 1.0, None),  # 13: stop
        (10.66, 1.7, (1.58313, 59.4)),
        (44.597, d15, None),  # 15
        (8.646, 1.98, (1.58313, 59.4)),
        (-43.414, 0.22, None),
        (16.689, 0.5, (1.80518, 25.4)),
        (4.515, 2.67, (1.51742, 52.4)),
        (-18.901, d20, None),  # 20
        (INF, 1.3, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9239450B2/example-3")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

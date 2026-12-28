"""US8134783B2/embodiment-8: zoom lens, 11 elements, 3.63 to 72.4 mm, f/1.85 to 3.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d17, d20
    1: (3.63, 1.85, 28.85, 0.55, 22.78, 5.66, 6.51),
    2: (9.89, 2.2, 11.43, 10.91, 12.41, 3.05, 9.12),
    3: (72.4, 3.5, 1.58, 21.28, 2.05, 9.31, 2.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-0.535812, -9.25135e-06, -2.55624e-07, -3.52289e-09),
    15: (-40.457, 2.09662e-04, -2.84336e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d17, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (44.412, 1.2, (1.84666, 23.8)),  # 1
        (22.58, 4.38, (1.60311, 60.6)),
        (-2093.893, 0.2, None),
        (22.19, 0.55, (2.008, 10.2)),
        (21.577, 2.62, (1.76735, 49.6)),  # 5
        (64.083, d6, None),
        (44.076, 0.8, (1.883, 40.8)),
        (6.32, 2.08, None),
        (-24.266, 0.5, (1.79909, 47.1)),
        (7.611, 0.8, None),  # 10
        (9.198, 1.52, (1.92286, 18.9)),
        (38.947, d12, None),
        (INF, 1.56, None),  # 13: stop
        (7.024, 3.36, (1.58313, 59.4)),
        (-44.323, 0.15, None),  # 15
        (11.237, 0.7, (1.84666, 23.8)),
        (6.476, d17, None),
        (12.608, 3.04, (1.48749, 70.2)),
        (-5.63, 0.6, (1.8061, 33.3)),
        (-9.706, d20, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8134783B2/embodiment-8")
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

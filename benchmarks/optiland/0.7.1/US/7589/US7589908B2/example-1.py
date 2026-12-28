"""US7589908B2/example-1: zoom lens, 11 elements, 4.94 to 58.17 mm, f/1.85 to 3. Optiland 0.7.1.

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
    1: (4.94, 1.85, 28.11, 0.7, 18.59, 5.81, 5.39),
    2: (23.49, 2.7, 6.41, 14.29, 5.0, 2.43, 8.78),
    3: (58.17, 3.0, 2.6, 18.58, 0.71, 8.79, 2.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.531511, -1.75571e-04, -2.15369e-06, -3.16337e-08),
    17: (-1.7331, -1.50969e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (42.952, 1.15, (1.84666, 23.9)),  # 1
        (21.753, 4.2, (1.60311, 60.6)),
        (-322.228, 0.18, None),
        (19.297, 2.65, (1.6968, 55.5)),
        (53.195, d5, None),  # 5
        (51.889, 0.7, (1.883, 40.8)),
        (5.592, 2.16, None),
        (-24.811, 0.6, (1.713, 53.9)),
        (12.701, 0.75, None),
        (10.804, 1.4, (1.92286, 18.9)),  # 10
        (39.919, d11, None),
        (9.298, 2.5, (1.58313, 59.4)),
        (INF, 1.3, None),
        (INF, 2.2, None),  # 14: stop
        (47.126, 0.6, (1.76182, 26.5)),  # 15
        (9.22, 0.26, None),
        (11.034, 2.25, (1.58313, 59.4)),
        (-56.284, d18, None),
        (15.643, 2.4, (1.804, 46.6)),
        (-12.062, 0.55, (1.84666, 23.9)),  # 20
        (-97.799, d21, None),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 1.51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7589908B2/example-1")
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

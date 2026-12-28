"""US8830597B2/example-5: zoom lens, 12 elements, 3.8 to 38.04 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d20
    1: (3.8, 1.85, 33.83, 0.85, 31.46, 7.49, 0.97, 6.63),
    2: (17.83, 2.69, 9.55, 21.07, 11.24, 0.85, 4.68, 9.56),
    3: (38.04, 3.0, 4.51, 30.63, 1.68, 2.68, 7.81, 4.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-2.94588, 1.17484e-04, 6.7135e-08, 1.4627e-08, 2.63374e-11, -9.12649e-13),
    14: (3.5498, 1.55804e-04, 3.98572e-07, 1.97233e-08, -2.51494e-10, 1.11981e-12),
    19: (-54.0403, 3.06317e-05, -8.47953e-07, -1.67404e-07, -1.40973e-09, 1.73863e-10),
    20: (-0.628974, 3.39396e-04, -3.81974e-06, -2.47412e-07, 4.00993e-10, 1.70105e-10),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (54.157, 1.5, (1.84666, 23.9)),  # 1
        (33.403, 5.43, (1.48749, 70.2)),
        (810.417, 0.2, None),
        (35.032, 3.35, (1.60311, 60.6)),
        (181.969, d5, None),  # 5
        (-435.202, 0.49, (1.883, 40.8)),
        (8.122, 3.2, None),
        (-22.785, 0.8, (1.6968, 55.5)),
        (26.186, 0.26, None),
        (16.247, 2.0, (1.92286, 18.9)),  # 10
        (64.624, d11, None),
        (INF, d12, None),  # 12: stop
        (13.293, 3.0, (1.58313, 59.4)),
        (-25.604, 4.33, None),
        (26.018, 0.5, (1.84666, 23.9)),  # 15
        (8.703, 0.76, None),
        (10.465, 3.27, (1.713, 53.9)),
        (-20.104, d18, None),
        (-31.746, 0.5, (1.58313, 59.4)),
        (7.996, d20, None),  # 20
        (11.605, 0.5, (1.84666, 23.9)),
        (7.213, 3.66, (1.6968, 55.5)),
        (-26.484, 2.5, None),
        (INF, 2.38, (1.544, 60)),
        (INF, 1.73, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8830597B2/example-5")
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

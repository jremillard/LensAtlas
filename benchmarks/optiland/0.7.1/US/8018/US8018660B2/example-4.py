"""US8018660B2/example-4: zoom lens, 10 elements, 3.8 to 52.43 mm, f/1.85 to 2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.8, 1.85, 25.35, 0.65, 20.84, 4.41, 7.27),
    2: (23.36, 2.29, 4.41, 15.56, 5.93, 2.03, 9.66),
    3: (52.43, 2.93, 1.97, 19.29, 2.2, 6.73, 4.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.263365, -1.70414e-05, 1.17295e-05, 2.82997e-07, 7.52104e-10),
    14: (-11.0995, 1.95663e-04, 2.58455e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (29.563, 1.0, (1.84666, 23.8)),  # 1
        (17.233, 3.65, (1.6968, 55.5)),
        (95.909, 0.2, None),
        (20.115, 2.49, (1.713, 53.9)),
        (44.929, d5, None),  # 5
        (27.958, 0.75, (1.83481, 42.7)),
        (4.668, 2.04, None),
        (-23.844, 0.7, (1.804, 46.6)),
        (12.368, 0.7, None),
        (10.214, 1.3, (1.92286, 18.9)),  # 10
        (50.247, d11, None),
        (INF, 0.8, None),  # 12: stop
        (7.898, 3.25, (1.58313, 59.4)),
        (-14.208, 0.5, None),
        (101.527, 0.7, (2.00069, 25.5)),  # 15
        (12.973, d16, None),
        (20.095, 0.4, (2.00069, 25.5)),
        (12.8, 1.3, (1.722, 67)),
        (-17.649, d19, None),
        (INF, 1.5, (1.51633, 64.1)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018660B2/example-4")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

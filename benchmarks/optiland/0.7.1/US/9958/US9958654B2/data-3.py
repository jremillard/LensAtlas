"""US9958654B2/data-3: zoom lens, 10 elements, 3.29 to 15.96 mm, f/1.8 to 1.85. Optiland 0.7.1.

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
    1: (3.29, 1.8, 25.58, 0.71, 7.78, 2.92, 2.83),
    2: (8.03, 1.85, 11.1, 5.24, 3.25, 2.09, 3.66),
    3: (15.96, 1.85, 5.64, 7.79, 0.7, 2.74, 3.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.38459e-03, -8.61057e-05, 6.79582e-06, -7.65123e-07),
    14: (0.0, 6.44714e-04, -1.65728e-05, 0.0, 0.0),
    17: (0.0, -3.87252e-04, -5.45593e-06, 1.7369e-07, -3.33737e-07),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (59.968, 0.6, (1.94595, 18)),  # 1
        (18.627, 2.48, (1.83481, 42.7)),
        (-57.1, 0.15, None),
        (9.55, 1.67, (1.83481, 42.7)),
        (15.617, d5, None),  # 5
        (28.005, 0.35, (1.91082, 35.3)),
        (4.437, 1.69, None),
        (-7.354, 0.3, (1.7725, 49.6)),
        (10.999, 1.26, None),
        (16.647, 0.94, (1.95906, 17.5)),  # 10
        (-44.421, d11, None),
        (INF, 0.0, None),  # 12: stop
        (4.059, 1.94, (1.6935, 53.2)),
        (-40.915, 0.15, None),
        (5.687, 0.35, (1.80809, 22.8)),  # 15
        (3.219, d16, None),
        (8.435, 1.68, (1.76802, 49.2)),
        (-5.628, 0.3, (1.95906, 17.5)),
        (-15.569, d19, None),
        (INF, 0.8, (1.51, 60)),  # 20
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9958654B2/data-3")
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

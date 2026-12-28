"""US9429767B2/table-21: zoom lens, 9 elements, 3.9 to 14.94 mm, f/2.75 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18, d24
    1: (3.9, 2.75, 37.77, 12.434, 1.54, 2.0, 0.370774),
    2: (8.6, 4.37, 19.17, 5.06, 3.156, 7.759, 0.37065),
    3: (14.94, 5.78, 11.1, 0.511, 10.282, 5.181, 0.373206),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -8.04478e-06, 1.10363e-05, -1.70802e-07),
    2: (0.0, -1.3239e-04, -8.43031e-06, 1.45845e-06),
    10: (0.0, -6.55041e-04, -4.06611e-06, 0.0),
    11: (0.0, 5.63002e-04, 7.62235e-06, 0.0),
    19: (0.0, 7.17734e-04, -9.9923e-05, 2.11002e-06),
    20: (0.0, 9.26918e-04, -1.32116e-04, 3.30208e-06),
}  # fmt: skip


def rows(d8, d16, d18, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (-57.878, 0.5, (1.59201, 67)),  # 1
        (5.604, 1.583, None),
        (INF, 5.815, (1.83481, 42.7)),
        (INF, 0.647, None),
        (-10.678, 0.5, (1.5168, 64.2)),  # 5
        (13.529, 0.1, None),
        (14.225, 1.094, (2.001, 29.1)),
        (2811.388, d8, None),
        (INF, 0.0, None),  # 9: stop
        (4.996, 1.717, (1.55332, 71.7)),  # 10
        (-12.988, 0.705, None),
        (12.825, 1.404, (1.59282, 68.6)),
        (-7.083, 0.8, (1.83481, 42.7)),
        (3.917, 0.353, None),
        (4.789, 1.618, (1.497, 81.6)),  # 15
        (-11.244, d16, None),
        (-16.974, 0.55, (1.437, 95.1)),
        (9.011, d18, None),
        (12.144, 1.588, (1.54358, 55.7)),
        (-15.657, 0.327, None),  # 20
        (INF, 4.935, (1.618, 63.4)),
        (INF, 0.2, None),
        (INF, 0.21, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9429767B2/table-21")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US8004772B2/table-41: zoom lens, 7 elements, 5.389 to 25.287 mm, f/2.91 to 6.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d17
    1: (5.3887, 2.90678, 37.644, 14.8608, 2.636, 3.839, 0.419595),
    2: (11.4765, 4.47443, None, 4.6809, 8.2604, 4.0496, 0.344691),
    3: (25.2865, 6.16111, None, 0.2, 21.7344, 2.6861, 0.393088),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.40153, 8.22636e-04, 7.20741e-06, -3.32095e-06, 2.82431e-07, -9.82219e-09, 1.18759e-10),
    3: (0.0, 1.68228e-04, 3.35892e-06, -2.18948e-06, 1.71047e-07, -5.51145e-09, 6.181e-11),
    5: (0.0, -8.68691e-04, -1.04599e-05, -4.13399e-07, -1.71635e-07, 3.28061e-08, -1.59341e-09),
    12: (0.0, 7.33143e-05, 8.19768e-07, -1.14709e-06, 1.69694e-07, -4.3425e-09, 0.0),
    13: (0.0, 3.98865e-04, -2.32267e-05, 1.39281e-06, 2.04809e-08, -9.18152e-10, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (63.47399, 1.06, (1.8528, 39)),  # 1
        (6.01722, 1.504, None),
        (8.59181, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (6.08005, 1.5677, (1.68863, 52.8)),  # 5
        (-35.80408, 0.1, None),
        (7.98466, 1.4863, (1.83481, 42.7)),
        (-7.5771, 0.01, (1.56732, 42.8)),
        (-7.5771, 0.4, (1.71736, 29.5)),
        (3.50287, 0.985, None),  # 10
        (INF, d11, None),  # 11: stop
        (-122.3927, 1.334, (1.68863, 52.8)),
        (-12.51244, d13, None),
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-41")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

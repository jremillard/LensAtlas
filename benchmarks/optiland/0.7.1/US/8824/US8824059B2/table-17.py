"""US8824059B2/table-17: zoom lens, 7 elements, 5.14 to 14.66 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d6, d14, d18
    1: (5.14, 2.8, 45.9, 4.804, 21.942, 8.092, 0.528961),
    2: (10.01, 3.7, 25.4, 3.73, 5.943, 13.784, 0.527764),
    3: (14.66, 4.6, 17.8, 3.467, 0.915, 19.093, 0.529208),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -1.322e-04, -2.369e-07, -9.911e-09),
    8: (0.0, -1.055e-04, -2.717e-06, 0.0),
    9: (0.0, 6.189e-04, -1.329e-05, 3.035e-07),
    13: (0.0, 1.117e-03, -1.573e-05, 0.0),
    14: (0.0, 7.728e-04, 1.441e-05, 0.0),
}  # fmt: skip


def rows(d4, d6, d14, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (73.182, 1.1, (1.804, 46.6)),  # 1
        (10.719, 4.324, None),
        (68.345, 1.2, (1.7725, 42.8)),
        (10.0, d4, None),
        (17.611, 2.618, (1.84666, 23.8)),  # 5
        (99.577, d6, None),
        (INF, 1.0, None),  # 7: stop
        (7.086, 5.452, (1.51103, 78.7)),
        (-22.847, 0.224, None),
        (17.191, 2.03, (1.497, 81.6)),  # 10
        (-15.017, 2.02, (1.834, 37.3)),
        (6.41, 0.748, None),
        (9.558, 2.296, (1.552, 65.6)),
        (-18.873, d14, None),
        (INF, 0.5, (1.51633, 64.1)),  # 15
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8824059B2/table-17")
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

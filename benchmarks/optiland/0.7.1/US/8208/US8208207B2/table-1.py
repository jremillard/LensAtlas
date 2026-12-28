"""US8208207B2/table-1: zoom lens, 5 elements, 4.043 to 19.609 mm, f/3.5 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (4.043, 3.5, 51.9, 12.867, 2.671, 2.73, 0.586836),
    2: (11.961, 6.317, 18.7, 2.787, 11.88, 1.975, 0.577658),
    3: (19.609, 5.95, 11.8, 0.676, 19.802, 1.65, 0.565837),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.15e-03, -3.445e-05, 3.067e-07, 0.0),
    2: (0.0, 7.822e-05, 6.137e-05, -3.078e-06, 0.0),
    3: (0.0, -1.709e-03, 6.876e-05, -2.105e-07, 0.0),
    4: (0.0, -1.539e-03, 6.483e-05, -3.518e-06, 4.908e-08),
    6: (0.0, -2.708e-04, 7.621e-05, 8.973e-06, -2.541e-07),
    7: (0.0, 4.792e-03, -7.778e-05, -3.044e-05, -1.369e-06),
    8: (0.0, -7.574e-03, 8.447e-04, -2.67e-04, 1.269e-06),
    9: (0.0, -1.3e-02, 1.876e-03, -6.454e-04, 5.676e-05),
    10: (0.0, -2.907e-05, 2.663e-05, -1.671e-06, -9.392e-08),
    11: (0.0, 4.846e-04, 2.346e-05, -2.254e-06, -5.106e-08),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-99.817, 0.653, (1.80139, 45.5)),  # 1
        (5.592, 1.623, None),
        (8.881, 1.413, (2.00178, 19.3)),
        (14.522, d4, None),
        (INF, 0.6, None),  # 5: stop
        (3.531, 2.163, (1.61881, 63.8)),
        (-19.275, 0.156, None),
        (4.911, 0.65, (1.84666, 23.8)),
        (2.542, d9, None),
        (-187.726, 1.516, (1.54358, 55.7)),  # 10
        (-8.864, d11, None),
        (INF, 0.4, (1.5168, 64.2)),
        (INF, 0.51, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208207B2/table-1")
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

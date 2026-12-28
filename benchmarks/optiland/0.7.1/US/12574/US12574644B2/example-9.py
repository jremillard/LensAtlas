"""US12574644B2/example-9: zoom lens, 12 elements, 20.61 to 67.92 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d17, d19, d23
    1: (20.61, 4.12, 43.93, 0.8, 21.74, 5.84, 6.18, 23.22),
    2: (36.06, 4.12, 30.95, 15.33, 9.47, 4.22, 4.92, 36.01),
    3: (67.92, 4.12, 17.65, 31.36, 2.0, 1.71, 2.5, 60.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.75046e-06, -1.54524e-08, 3.07598e-11, 0.0),
    7: (0.0, -4.09005e-06, -2.24898e-08, -4.87715e-11, 0.0),
    13: (0.0, -7.4192e-07, 3.73579e-09, 4.74642e-11, 0.0),
    14: (0.0, 1.67881e-05, -5.31183e-08, 3.80372e-10, -1.7411e-12),
    18: (0.0, -5.70619e-06, -4.64821e-08, 0.0, 0.0),
    19: (0.0, 4.47491e-05, -7.21873e-08, 1.89339e-10, 0.0),
    22: (0.0, -3.84662e-06, -9.73329e-08, 9.91278e-11, 0.0),
    23: (0.0, -4.68484e-06, -9.19649e-09, -7.46306e-11, 0.0),
}  # fmt: skip


def rows(d3, d11, d17, d19, d23):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (73.623, 1.7, (1.86966, 20)),  # 1
        (54.681, 7.0, (1.72916, 54.7)),
        (332.373, d3, None),
        (112.822, 1.3, (1.76385, 48.5)),
        (14.111, 8.51, None),  # 5
        (-57.867, 1.0, (1.76802, 49.2)),
        (46.635, 0.2, None),
        (31.025, 6.12, (1.77047, 29.7)),
        (-48.121, 1.32, None),
        (-24.359, 1.0, (1.497, 81.6)),  # 10
        (-48.664, d11, None),
        (INF, 1.55, None),  # 12: stop
        (26.696, 7.98, (1.58313, 59.5)),
        (-28.778, 0.2, None),
        (-73.914, 5.89, (1.497, 81.6)),  # 15
        (-13.975, 1.0, (1.7495, 35.3)),
        (471.087, d17, None),
        (46.673, 5.77, (1.4971, 81.6)),
        (-17.742, d19, None),
        (-49.406, 2.02, (1.84666, 23.8)),  # 20
        (-29.74, 0.96, None),
        (-48.807, 2.34, (1.76802, 49.2)),
        (33.29, d23, None),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12574644B2/example-9")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

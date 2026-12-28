"""US8625204B2/example-2: zoom lens, 8 elements, 4.4 to 34 mm, f/3.23 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (4.4, 3.23, 37.14, 0.92, 14.46, 3.83, 3.11),
    2: (11.53, 4.26, 18.57, 8.28, 5.72, 5.92, 6.03),
    3: (34.0, 6.08, 6.5, 16.44, 0.95, 14.98, 8.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (361.947, -1.95585e-04, 6.69951e-06, -1.40824e-07, -5.75275e-10),
    5: (-0.589189, 3.27647e-04, -4.65785e-06, 2.94644e-06, -1.08576e-07),
    11: (-0.0759968, -7.5317e-04, 4.48745e-05, -1.43274e-05, 2.18422e-06),
    12: (-38.4147, 4.17036e-04, 1.13711e-04, -2.43349e-05, 3.66953e-06),
    16: (0.977128, 5.02537e-05, 1.3867e-05, 1.16733e-06, 9.66865e-08),
    17: (22.8117, 1.56496e-04, 4.88771e-05, -2.47583e-06, 3.13609e-07),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (23.64, 0.5, (2.14352, 17.8)),  # 1
        (20.076, 3.0, (1.72916, 54.7)),
        (526.919, d3, None),
        (117.52, 0.5, (1.85135, 40.1)),
        (5.536, 2.79, None),  # 5
        (-17.976, 0.3, (1.61766, 57.9)),
        (21.173, 0.15, None),
        (11.793, 1.1, (1.94595, 18)),
        (41.899, d9, None),
        (INF, 0.0, None),  # 10: stop
        (4.431, 1.58, (1.60801, 63.6)),
        (-38.15, 0.25, None),
        (4.986, 0.55, (1.94595, 18)),
        (3.361, 0.73, None),
        (INF, d15, None),  # 15
        (9.497, 1.28, (1.55332, 71.7)),
        (28.353, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 2.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8625204B2/example-2")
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

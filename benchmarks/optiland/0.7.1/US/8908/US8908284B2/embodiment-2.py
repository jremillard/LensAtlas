"""US8908284B2/embodiment-2: zoom lens, 13 elements, 18.5 to 53.35 mm, f/3.6 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13, d25, d29
    1: (18.5, 3.6, 36.44, 0.64, 9.68, 3.31, 3.82, 12.62, 0.501638),
    2: (33.53, 4.72, 22.16, 12.33, 3.51, 4.9, 2.24, 22.7, 0.476444),
    3: (53.35, 5.88, 14.36, 22.65, 0.62, 6.07, 1.06, 32.77, 0.535763),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (11.7889, -1.33689e-04, -2.50949e-06, -6.04062e-08, -1.74258e-09, 7.19571e-11),
    19: (0.0, 1.99647e-04, -2.33047e-06, 7.26332e-08, -4.80612e-09, 9.66776e-11),
    23: (-13.0942, -2.56689e-05, -6.31439e-09, 5.41738e-10, -3.94493e-12, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (50.562, 1.7, (1.84666, 23.9)),  # 1
        (33.313, 4.76, (1.713, 53.9)),
        (247.631, d3, None),
        (44.999, 1.2, (1.883, 40.8)),
        (11.109, 5.16, None),  # 5
        (-38.138, 1.0, (1.83481, 42.7)),
        (49.133, 0.1, None),
        (23.786, 2.19, (1.94595, 18)),
        (182.183, d9, None),
        (19.827, 1.35, (1.7725, 49.6)),  # 10
        (64.764, d11, None),
        (-15.116, 0.55, (1.834, 37.2)),
        (-39.003, d13, None),
        (13.334, 4.28, (1.6968, 55.5)),
        (-14.349, 0.6, (1.84666, 23.9)),  # 15
        (-27.315, 0.8, None),
        (INF, 2.0, None),  # 17: stop
        (42.954, 1.38, (1.58313, 59.4)),
        (169.626, 3.6, None),
        (-55.761, 0.6, (1.90366, 31.3)),  # 20
        (25.575, 5.11, None),
        (41.137, 2.0, (1.52996, 55.8)),
        (53.391, 0.94, None),
        (-481.473, 1.39, (1.84666, 23.9)),
        (-51.207, d25, None),  # 25
        (INF, 1.21, (1.51633, 64.1)),
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908284B2/embodiment-2")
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

"""US8908284B2/embodiment-7: zoom lens, 12 elements, 18.5 to 53.35 mm, f/3.6 to 5.88. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13, d21, d23, d27
    1: (18.5, 3.6, 36.44, 0.6, 9.14, 3.19, 4.94, 8.85, 13.49, 0.502164),
    2: (33.8, 4.73, 22.01, 11.65, 3.03, 5.47, 2.67, 8.92, 24.11, 0.490508),
    3: (53.35, 5.88, 10.2, 21.47, 0.6, 7.09, 1.05, 9.48, 34.25, 0.490871),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (-33.3163, -1.55986e-04, -4.62425e-07, -3.50894e-07, 1.57963e-08, -2.45153e-10),
    19: (0.0, 2.00254e-05, 5.90578e-07, -2.3124e-07, 1.26439e-08, -2.16377e-10),
    23: (4.59006, 5.99849e-07, 8.01623e-09, -3.63247e-10, 1.56772e-12, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (52.377, 1.7, (1.84666, 23.8)),  # 1
        (34.328, 4.8, (1.72916, 54.7)),
        (291.565, d3, None),
        (45.828, 1.2, (1.883, 40.8)),
        (12.265, 5.23, None),  # 5
        (-43.981, 1.0, (1.83481, 42.7)),
        (34.823, 0.16, None),
        (24.376, 2.3, (1.95906, 17.5)),
        (286.705, d9, None),
        (20.886, 1.25, (1.7725, 49.6)),  # 10
        (54.345, d11, None),
        (-16.27, 0.55, (1.834, 37.2)),
        (-50.412, d13, None),
        (13.537, 4.25, (1.72916, 54.7)),
        (-15.268, 0.6, (1.84666, 23.8)),  # 15
        (-33.337, 0.8, None),
        (INF, 2.0, None),  # 17: stop
        (36.587, 1.35, (1.55332, 71.7)),
        (95.95, 2.88, None),
        (-92.213, 0.6, (1.91082, 35.3)),  # 20
        (29.079, d21, None),
        (26.737, 1.8, (1.9027, 31)),
        (47.758, d23, None),
        (INF, 1.21, (1.51633, 64.1)),
        (INF, 1.1, None),  # 25
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908284B2/embodiment-7")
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

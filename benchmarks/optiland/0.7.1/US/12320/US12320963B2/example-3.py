"""US12320963B2/example-3: zoom lens, 16 elements, 14.42 to 33.95 mm, f/4.08 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d18, d23, d25, d27
    1: (14.42, 4.08, 53.26, 27.76, 4.14, 1.4, 7.46, 3.78),
    2: (24.42, 4.08, None, 8.0, 2.93, 2.29, 6.57, 17.21),
    3: (33.95, 4.12, None, 2.38, 1.3, 1.88, 6.97, 32.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -4.03233e-05, 2.8431e-07, -1.85419e-09, 6.48125e-12, -1.22378e-14, 9.28892e-18),
    4: (-0.560601, -6.16452e-05, 2.38219e-07, -1.71089e-09, -6.46493e-12, 6.50194e-14, -1.76965e-16),
    22: (0.0, -1.67837e-05, -3.64843e-08, 1.07618e-09, -1.2435e-11, 7.09601e-14, 0.0),
    23: (0.0, 1.93177e-05, -1.27575e-07, 6.12378e-10, -8.15372e-12, 4.33482e-14, 0.0),
    26: (0.0, 2.55101e-05, -2.64846e-07, -4.5496e-10, 8.83199e-12, -3.33076e-14, 0.0),
    27: (0.0, 3.69079e-05, -2.56285e-07, 4.52183e-10, 1.4725e-12, -6.14678e-15, 0.0),
}  # fmt: skip


def rows(d8, d18, d23, d25, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (53.599, 1.4, (1.7725, 49.6)),  # 1
        (18.113, 5.22, None),
        (22.075, 2.2, (1.58313, 59.4)),
        (10.628, 10.87, None),
        (-44.745, 1.0, (1.497, 81.5)),  # 5
        (57.018, 0.2, None),
        (34.464, 5.0, (1.834, 37.2)),
        (-232.206, d8, None),
        (INF, 0.3, None),  # 9: stop
        (28.19, 0.9, (1.95375, 32.3)),  # 10
        (16.928, 4.39, (1.6398, 34.5)),
        (92.174, 0.15, None),
        (22.781, 0.9, (1.91082, 35.3)),
        (13.865, 7.08, (1.51633, 64.1)),
        (-77.716, 1.33, None),  # 15
        (-101.166, 0.7, (1.72047, 34.7)),
        (22.54, 2.37, (2.00069, 25.5)),
        (52.661, d18, None),
        (27.758, 0.9, (1.804, 46.5)),
        (13.29, 6.78, (1.497, 81.5)),  # 20
        (-85.129, 0.2, None),
        (31.208, 6.99, (1.497, 81.5)),
        (-21.124, d23, None),
        (97.737, 0.75, (1.804, 46.5)),
        (22.02, d25, None),  # 25
        (-83.892, 1.6, (1.854, 40.4)),
        (1997.53, d27, None),
        (-426.907, 5.12, (1.48749, 70.2)),
        (-49.575, 14.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12320963B2/example-3")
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

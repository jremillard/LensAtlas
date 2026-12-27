"""US9052495B2/example-4: zoom lens, 15 elements, 10.3 to 21.34 mm, f/3.5 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d8, d14, d18, d29
    1: (10.3, 3.5, 21.14, 1.0, 8.92, 35.0),
    2: (15.0, 4.6, 9.36, 4.7, 5.54, 41.57),
    3: (21.34, 4.6, 2.0, 8.26, 1.64, 51.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.94704e-05, -5.82827e-08, 8.40205e-11, -6.6591e-14, 2.46886e-17),
    3: (0.0, 5.60878e-05, -7.60144e-08, -4.65255e-11, -6.09475e-13, -1.77724e-15),
    4: (0.0, 6.28598e-05, 1.26549e-07, -1.4628e-09, -1.42785e-12, 5.23282e-15),
    22: (0.0, 1.05153e-05, 2.20969e-07, -5.59498e-10, -4.5298e-11, -2.54116e-13),
    23: (0.0, 6.18289e-06, 9.01131e-09, 1.64368e-09, 2.05006e-11, -1.01968e-12),
    29: (0.0, 2.90768e-05, -5.88992e-08, 2.76267e-09, -2.84468e-11, 1.22038e-13),
}  # fmt: skip


def rows(d8, d14, d18, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (-372.367, 3.5, (1.58313, 59.4)),  # 1
        (16.35, 3.58, None),
        (21.886, 2.0, (1.6404, 18.9)),
        (19.097, 11.45, None),
        (-72.041, 1.31, (1.65844, 50.9)),  # 5
        (21.824, 0.32, None),
        (22.608, 4.56, (1.84666, 23.8)),
        (65.598, d8, None),
        (93.4, 1.41, (1.91082, 35.3)),
        (10.96, 3.39, (1.61293, 37)),  # 10
        (-112.95, 2.0, None),
        (INF, 1.21, None),  # 12: stop
        (23.513, 3.02, (1.51742, 52.4)),
        (-22.43, d14, None),
        (-55.811, 0.8, (1.883, 40.8)),  # 15
        (32.04, 0.15, None),
        (24.611, 2.25, (1.84666, 23.8)),
        (92.214, d18, None),
        (31.37, 4.32, (1.48749, 70.2)),
        (-17.201, 1.0, (1.80518, 25.4)),  # 20
        (25.438, 0.2, None),
        (28.353, 2.39, (1.6404, 18.9)),
        (-226.849, 0.29, None),
        (-142.155, 3.99, (1.48749, 70.2)),
        (-17.985, 0.15, None),  # 25
        (60.79, 1.0, (1.5311, 55.9)),
        (16.576, 0.05, None),
        (16.576, 6.14, (1.48749, 70.2)),
        (-143.986, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9052495B2/example-4")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

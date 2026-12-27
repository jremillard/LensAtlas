"""US9052495B2/example-5: zoom lens, 15 elements, 10.3 to 21.34 mm, f/3.5 to 4.6. Optiland 0.7.1.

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
    1: (10.3, 3.5, 21.65, 1.0, 10.5, 35.0),
    2: (15.15, 4.6, 9.33, 5.5, 6.22, 41.57),
    3: (21.34, 4.6, 2.0, 9.08, 1.64, 51.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.86394e-05, -5.69472e-08, 8.46323e-11, -6.91093e-14, 2.64754e-17),
    3: (0.0, 9.01824e-05, -6.68018e-08, -1.49075e-11, -5.39157e-13, -1.02385e-15),
    4: (0.0, 1.0133e-04, 2.25259e-07, -1.29504e-09, -1.14361e-12, 3.26356e-15),
    22: (0.0, 1.79686e-05, 3.43912e-07, 1.04995e-09, -4.90873e-11, -4.35795e-14),
    23: (0.0, 3.15368e-06, 1.31291e-07, 1.54175e-09, 3.97578e-11, -9.15449e-13),
    29: (0.0, 2.88258e-05, -5.85339e-08, 2.72191e-09, -2.3126e-11, 9.54498e-14),
}  # fmt: skip


def rows(d8, d14, d18, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (-389.156, 3.5, (1.58313, 59.4)),  # 1
        (17.048, 3.32, None),
        (34.838, 2.0, (1.6404, 18.9)),
        (26.062, 12.14, None),
        (-56.579, 1.31, (1.65844, 50.9)),  # 5
        (25.399, 0.27, None),
        (26.084, 3.72, (1.84666, 23.8)),
        (94.316, d8, None),
        (51.845, 1.41, (1.91082, 35.3)),
        (10.841, 3.28, (1.61293, 37)),  # 10
        (1648.332, 2.0, None),
        (INF, 1.24, None),  # 12: stop
        (23.683, 2.96, (1.51742, 52.4)),
        (-22.69, d14, None),
        (-60.281, 0.8, (1.883, 40.8)),  # 15
        (27.442, 0.15, None),
        (24.399, 2.13, (1.84666, 23.8)),
        (139.226, d18, None),
        (30.528, 4.43, (1.48749, 70.2)),
        (-20.435, 1.0, (1.80518, 25.4)),  # 20
        (25.377, 0.2, None),
        (30.342, 2.46, (1.6355, 23.9)),
        (-53.965, 0.28, None),
        (-52.094, 2.65, (1.48749, 70.2)),
        (-28.914, 0.15, None),  # 25
        (197.311, 1.0, (1.49866, 43.1)),
        (17.673, 0.05, None),
        (17.673, 7.51, (1.48749, 70.2)),
        (-32.74, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9052495B2/example-5")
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

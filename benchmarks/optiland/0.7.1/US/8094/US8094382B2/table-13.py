"""US8094382B2/table-13: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 15.841, 3.112, 2.883, 0.587068),
    2: (9.62, 3.7, 6.03, 7.966, 2.711, 0.585732),
    3: (19.42, 5.9, 1.0, 18.076, 1.61, 0.583333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.855e-04, 4.537e-06, -3.887e-07, 4.282e-09),
    4: (0.0, -6.457e-04, 5.67e-05, -2.031e-06, 0.0),
    5: (0.0, -1.039e-03, 2.796e-05, -1.046e-06, 0.0),
    6: (0.0, -3.049e-04, -1.155e-06, 0.0, 0.0),
    10: (0.0, -3.215e-03, -3.05e-04, -7.334e-05, 2.029e-06),
    11: (0.0, 9.505e-04, -9.294e-05, -1.018e-04, 1.002e-05),
    12: (0.0, 5.741e-04, -2.488e-05, 1.098e-06, 0.0),
    13: (0.0, 9.255e-04, -4.512e-05, 1.552e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (68.03, 0.7, (1.6968, 55.5)),  # 1: stop
        (10.108, 1.247, None),
        (22.833, 1.0, (1.54358, 55.7)),
        (5.719, 0.853, None),
        (5.926, 2.1, (1.60641, 27.2)),  # 5
        (13.283, d6, None),
        (4.766, 2.0, (1.883, 40.8)),
        (-7.426, 0.5, (1.76182, 26.6)),
        (4.79, 0.55, None),
        (4.586, 1.1, (1.54358, 55.7)),  # 10
        (4.908, d11, None),
        (19.16, 1.8, (1.54358, 55.7)),
        (-17.349, d13, None),
        (INF, 0.35, (1.51633, 64.1)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8094382B2/table-13")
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

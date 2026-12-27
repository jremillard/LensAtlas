"""US8503099B2/example-2: zoom lens, 11 elements, 6.49 to 18.35 mm, f/3.28 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d17, d22, d26
    1: (6.49, 3.28, 1.3733, 7.3787, 5.0253, 5.9477, 0.586931),
    2: (12.42, 3.89, 5.6158, 3.1362, 2.6114, 8.3616, 0.58295),
    3: (18.35, 4.4, 7.702, 1.05, 1.1, 9.873, 0.58017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.5215, 3.9133e-05, -1.9315e-07, 3.1162e-09, -3.5747e-11),
    8: (-10.0, 1.4631e-03, -4.9164e-05, 2.1048e-06, -2.6229e-08),
    13: (-0.689, 4.3394e-05, 1.0663e-05, -4.6198e-07, 4.5396e-08),
    19: (-2.761, 1.0693e-04, 6.5769e-06, -2.4528e-07, 8.6823e-10),
}  # fmt: skip


def rows(d6, d11, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (24.5, 0.8, (1.92286, 18.9)),  # 1
        (9.9772, 2.95, None),
        (INF, 8.5, (1.83481, 42.71)),
        (INF, 0.2, None),
        (16.6, 2.63, (1.77377, 47.18)),  # 5
        (-24.8401, d6, None),
        (74.7674, 1.0, (1.8208, 42.71)),
        (9.4961, 1.39, None),
        (-10.0785, 0.7, (1.788, 47.37)),
        (11.0108, 1.35, (1.92286, 18.9)),  # 10
        (-140.1574, d11, None),
        (INF, 0.5, None),  # 12: stop
        (7.2743, 1.39, (1.6935, 53.2)),
        (-26.2141, 0.15, None),
        (13.0403, 1.59, (1.6516, 58.55)),  # 15
        (-5.7472, 0.7, (1.83481, 42.71)),
        (7.0, d17, None),
        (9.8799, 1.69, (1.58913, 61.16)),
        (-11.2538, 0.1, None),
        (6.8394, 2.19, (1.48749, 70.23)),  # 20
        (-15.4997, 0.8, (1.79504, 28.54)),
        (6.0883, d22, None),
        (INF, 0.65, (1.54437, 70.51)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8503099B2/example-2")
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

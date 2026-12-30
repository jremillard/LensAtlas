"""Small zoom lens for an electronic camera, 2.75-5.5 mm, F/1.7-2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d5, d8
    1: (5.053, 0.323, 1.40448),
    2: (0.45, 4.926, 1.40448),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.0012527, -7.9555e-07, 1.4713e-06, 5.5037e-08, 1.5157e-09, -9.3093e-12),
    2: (0.0, -0.012812, -8.166e-05, -0.00028414, -1.1018e-05, 1.6584e-05, 6.292e-06),
    3: (0.0, -0.0069214, -0.011828, -0.0026848, 0.00132, 0.00084427, -0.00028703),
    5: (0.0, 0.0058279, -0.0051619, -0.00055055, 0.00073209, 0.00023819, -0.00011639),
    6: (0.0, -0.0021316, 0.00061825, 9.9131e-07, -4.882e-06, -1.5303e-06, 2.2678e-07),
    8: (0.0, 0.029516, -0.0016791, -0.00019826, 3.9826e-05, 2.034e-05, -2.2356e-06),
}  # fmt: skip


def rows(d2, d5, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (6.2798, 3.81301, 1.49354),  # 1
        (2.3184, d2, None),
        (-8.6346, 1.14, 1.48914),
        (INF, 1.14707, 1.48914),
        (-2.5287, d5, None),  # 5
        (4.4628, 1.42354, 1.65222),
        (2.3232, 3.769, 1.48914),
        (-2.4592, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5745301A/table-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))

"""US8503099B2/table-1: zoom lens, 11 elements, 6.49 to 18.35 mm, f/3.25 to 4.44. Optiland 0.7.1.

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
    1: (6.49, 3.25, 1.3662, 7.3857, 5.4454, 6.1696, 0.579626),
    2: (13.0, 3.92, 5.9198, 2.8321, 2.6465, 8.9684, 0.575451),
    3: (18.35, 4.44, 7.7019, 1.05, 1.1, 10.515, 0.573606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.8966, 3.374e-05, -2.5195e-07, 2.9256e-09, -2.3805e-11),
    8: (-9.9802, 1.2224e-03, -3.6939e-05, 1.5818e-06, -1.8716e-08),
    13: (-0.6371, 2.1443e-05, 9.5031e-06, -4.2244e-07, 3.9902e-08),
    19: (4.7565, 7.8405e-04, 1.728e-05, -2.5355e-07, 2.9997e-08),
}  # fmt: skip


def rows(d6, d11, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (30.0, 0.8, (1.92286, 18.9)),  # 1
        (10.8266, 2.76, None),
        (INF, 10.5, (1.883, 40.76)),
        (INF, 0.2, None),
        (17.6854, 2.54, (1.77377, 47.18)),  # 5
        (-24.9579, d6, None),
        (49.4226, 1.0, (1.8061, 40.88)),
        (10.1943, 1.32, None),
        (-11.0741, 0.7, (1.7725, 49.6)),
        (8.9104, 1.4, (1.92286, 18.9)),  # 10
        (66.6471, d11, None),
        (INF, 0.5, None),  # 12: stop
        (8.0543, 1.33, (1.6935, 53.2)),
        (-23.6288, 0.1, None),
        (14.5229, 1.55, (1.6516, 58.55)),  # 15
        (-5.8631, 0.7, (1.83481, 42.71)),
        (8.2446, d17, None),
        (9.6258, 2.04, (1.58913, 61.16)),
        (-11.5184, 0.1, None),
        (6.9573, 2.15, (1.48749, 70.23)),  # 20
        (-18.4789, 0.8, (1.79504, 28.54)),
        (5.7682, d22, None),
        (INF, 0.65, (1.54437, 70.51)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8503099B2/table-1")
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

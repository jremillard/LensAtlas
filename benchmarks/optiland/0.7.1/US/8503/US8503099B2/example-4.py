"""US8503099B2/example-4: zoom lens, 11 elements, 6.49 to 18.35 mm, f/3.48 to 4.44. Optiland 0.7.1.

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
    1: (6.49, 3.48, 1.3281, 7.0747, 4.7632, 4.6997, 0.59989),
    2: (12.42, 4.07, 5.1578, 3.245, 2.4074, 7.0555, 0.599991),
    3: (18.35, 4.44, 7.2028, 1.2, 1.2377, 8.2252, 0.600044),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.5628, 5.9061e-05, -4.288e-07, 6.8266e-10, 2.156e-11),
    8: (-10.0, 1.4768e-03, -4.297e-05, 3.4527e-07, 8.8838e-08),
    13: (-0.5521, 4.1008e-05, 2.5708e-05, -2.5079e-06, 1.8686e-07),
    19: (-10.0, -4.8117e-04, 3.5584e-05, -1.1993e-06, 1.2638e-08),
}  # fmt: skip


def rows(d6, d11, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (29.3816, 0.85, (1.94595, 17.98)),  # 1
        (10.998, 2.45, None),
        (INF, 9.0, (1.83481, 42.71)),
        (INF, 0.2, None),
        (14.0983, 2.6, (1.77377, 47.18)),  # 5
        (-26.4642, d6, None),
        (-64.221, 0.9, (1.8208, 42.71)),
        (9.3699, 1.4, None),
        (-12.3854, 0.8, (1.816, 46.62)),
        (10.6993, 1.35, (1.94595, 17.98)),  # 10
        (-299.4574, d11, None),
        (INF, 0.5, None),  # 12: stop
        (7.7797, 1.45, (1.68863, 52.85)),
        (-22.4777, 0.2, None),
        (14.8768, 1.9, (1.64, 60.09)),  # 15
        (-4.8081, 0.8, (1.83481, 42.71)),
        (9.2275, d17, None),
        (9.831, 2.15, (1.58913, 61.16)),
        (-11.1803, 0.1, None),
        (7.11, 2.15, (1.48749, 70.23)),  # 20
        (-13.1759, 0.8, (1.79504, 28.69)),
        (6.0262, d22, None),
        (INF, 0.65, (1.54437, 70.51)),
        (INF, 1.4, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8503099B2/example-4")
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

"""US8179608B2/example-3: zoom lens, 12 elements, 7.01 to 66.05 mm, f/3.1 to 5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d11, d13, d22, d25
    1: (7.01, 3.1, 0.8, 9.9, 17.38, 6.09, 6.25),
    2: (16.03, 3.87, 6.01, 4.41, 9.47, 11.4, 8.84),
    3: (66.05, 5.29, 13.95, 0.81, 1.3, 24.22, 4.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (1.05465, -1.04012e-05, -2.08392e-07, 1.71915e-08, -2.3109e-10),
    14: (-0.314719, -3.46263e-05, -5.27233e-07, -5.05083e-09, 0.0),
    19: (-0.494445, -6.46254e-05, 1.87297e-06, -8.20531e-08, 2.59845e-09),
    23: (-2.85212, 7.06178e-05, 1.90757e-07, -3.71326e-09, 5.53717e-11),
}  # fmt: skip


def rows(d5, d11, d13, d22, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (52.692, 1.25, (1.84666, 23.8)),  # 1
        (24.453, 3.65, (1.59201, 67)),
        (-314.042, 0.08, None),
        (22.322, 2.97, (1.7725, 49.6)),
        (92.104, d5, None),  # 5
        (996.194, 0.75, (1.883, 40.8)),
        (8.237, 3.2, None),
        (-18.437, 1.0, (1.7725, 49.6)),
        (29.095, 0.05, None),
        (17.97, 1.59, (1.94595, 18)),  # 10
        (-770.652, d11, None),
        (INF, 8.75, (1.834, 37.2)),
        (INF, d13, None),
        (7.589, 3.12, (1.58913, 61.1)),
        (-32.045, 0.28, None),  # 15
        (-42.744, 0.55, (1.7495, 35.3)),
        (13.097, 1.68, None),
        (INF, 2.47, None),  # 18: stop
        (11.489, 2.84, (1.497002, 81.6)),
        (-49.234, 3.95, None),  # 20
        (-6.447, 0.75, (1.7432, 49.3)),
        (-10.771, d22, None),
        (17.283, 3.3, (1.6935, 53.2)),
        (-37.586, 0.6, (1.84666, 23.9)),
        (-7541.539, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8179608B2/example-3")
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

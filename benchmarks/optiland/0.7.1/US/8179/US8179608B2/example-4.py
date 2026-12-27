"""US8179608B2/example-4: zoom lens, 13 elements, 6.25 to 60.12 mm, f/3.1 to 5.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d11, d15, d24, d27
    1: (6.25, 3.1, 0.7, 4.69, 16.34, 7.2, 5.32),
    2: (15.15, 4.09, 5.13, 2.33, 5.11, 13.22, 10.52),
    3: (60.12, 5.19, 15.46, 0.82, 0.5, 24.31, 4.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.19677, -2.31685e-05, 3.97075e-07, -1.83993e-08, 7.05119e-10),
    16: (-0.445643, -6.13487e-05, -1.09451e-06, 2.78333e-09, 0.0),
    21: (-0.570223, -6.90837e-05, 2.19332e-06, -1.30202e-07, 3.74301e-09),
    25: (0.43493, 3.63367e-07, -2.58112e-07, 8.93125e-09, -5.95764e-11),
}  # fmt: skip


def rows(d5, d11, d15, d24, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (43.164, 1.25, (1.84666, 23.8)),  # 1
        (22.5, 3.63, (1.59201, 67)),
        (294.86, 0.08, None),
        (23.789, 3.09, (1.7725, 49.6)),
        (116.383, d5, None),  # 5
        (476.092, 1.0, (1.84862, 40)),
        (7.55, 2.99, None),
        (-16.254, 0.75, (1.7725, 49.6)),
        (21.781, 0.08, None),
        (14.677, 1.55, (1.94595, 18)),  # 10
        (510.339, d11, None),
        (INF, 8.75, (1.834, 37.2)),
        (INF, 1.2, None),
        (-42.265, 0.5, (1.48749, 70.2)),
        (-85.761, d15, None),  # 15
        (7.228, 2.55, (1.58913, 61.1)),
        (-50.715, 0.14, None),
        (78.471, 0.55, (1.8061, 33.3)),
        (10.061, 1.78, None),
        (INF, 3.18, None),  # 20: stop
        (11.789, 2.51, (1.497002, 81.6)),
        (-39.467, 4.54, None),
        (-7.255, 0.55, (1.7432, 49.3)),
        (-10.395, d24, None),
        (18.795, 2.45, (1.6935, 53.2)),  # 25
        (-41.1, 0.55, (1.84666, 23.9)),
        (453.607, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8179608B2/example-4")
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

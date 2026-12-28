"""US8208205B2/embodiment-9: zoom lens, 5 elements, 6.68 to 18.95 mm, f/3.31 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.68, 3.31, 30.12, 13.96, 10.76, 0.985004),
    2: (12.82, 4.53, 16.82, 3.86, 15.44, 0.988683),
    3: (18.95, 5.76, 11.56, 0.3, 20.12, 0.994133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.371092, -3.62957e-04, 7.04205e-06, -5.85284e-07, 1.10575e-08),
    5: (0.0, -9.28525e-04, -2.57481e-05, -1.41762e-05, 5.24145e-07),
    6: (0.0, -1.26401e-03, -8.51305e-05, 0.0, 0.0),
    10: (0.0, 1.87968e-03, 1.27564e-04, -2.86218e-06, -4.5082e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (-18.465, 1.0, (1.85135, 40.1)),  # 1
        (8.69, 1.8, None),
        (17.014, 1.5, (1.84666, 23.8)),
        (-130.205, d4, None),
        (5.388, 2.0, (1.59201, 67)),  # 5: stop
        (-9.087, 0.3, None),
        (-4.695, 0.8, (1.51633, 64.1)),
        (-5.288, 0.1, None),
        (17.629, 0.5, (1.80486, 24.7)),
        (6.292, d10, None),  # 10
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-9")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

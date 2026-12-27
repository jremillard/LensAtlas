"""US9804371B2/embodiment-1: zoom lens, 8 elements, 10.4 to 30 mm, f/2.06 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, d4, d6, d15, d17
    1: (10.4, 2.06, 17.46, 0.0, 7.77, 5.12),
    2: (15.85, 3.75, 6.72, 2.63, 14.97, 3.85),
    3: (30.0, 4.9, 1.44, -0.18, 29.95, 2.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.65961e-05, 8.0451e-07, -5.60379e-09, -1.8101e-11, 2.63709e-13),
    2: (0.132245, -9.53359e-05, -4.31947e-07, 2.83384e-08, -6.45846e-10, 3.74432e-12),
    7: (0.0, -1.14474e-04, -6.39836e-07, -4.86347e-09, -3.57225e-11, 0.0),
    8: (0.0, -5.86274e-06, 2.50952e-07, -3.51576e-09, 0.0, 0.0),
    14: (0.0, -7.75182e-05, 1.40589e-07, -1.78341e-07, 0.0, 0.0),
    17: (0.0, 2.07327e-05, -1.89462e-07, 8.61167e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-101.53, 1.0, (1.85135, 40.1)),  # 1
        (11.563, 2.59, None),
        (17.158, 1.68, (2.00272, 19.3)),
        (34.327, d4, None),
        (INF, 0.0, None),  # 5
        (INF, d6, None),  # 6: stop
        (11.513, 2.45, (1.88202, 37.2)),
        (-158.863, 0.2, None),
        (12.241, 2.1, (1.883, 40.8)),
        (-46.577, 0.5, (1.85478, 24.8)),  # 10
        (6.04, 2.24, None),
        (-17.396, 0.5, (1.8061, 33.3)),
        (15.807, 2.21, (1.85135, 40.1)),
        (-13.421, 0.37, None),
        (INF, d15, None),  # 15
        (44.289, 3.17, (1.59201, 67)),
        (-33.829, d17, None),
        (INF, 1.09, (1.51633, 64.1)),
        (INF, 1.61, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9804371B2/embodiment-1")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
print(json.dumps(out))

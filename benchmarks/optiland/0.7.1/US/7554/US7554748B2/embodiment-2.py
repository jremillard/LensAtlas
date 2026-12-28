"""US7554748B2/embodiment-2: zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9
    1: (4.5, 2.8, 4.81, 4.49),
    2: (6.75, 4.0, 1.6, 5.77),
    3: (9.0, 5.0, 0.0, 7.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.89009e-03, -1.01406e-03, 2.16546e-04, -3.89653e-05),
    4: (0.0, -9.23171e-03, 6.94278e-05, -1.1014065e-04, -3.40475e-06),
    8: (0.0, 9.7394e-02, -1.2124e-02, 1.0219e-03, 3.6711962e-04),
    9: (0.0, 8.8499e-02, -2.64938e-03, 1.93095e-03, 5.5377737e-04),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (7.995, 0.4, (1.69673, 56.42)),  # 1
        (2.885, 1.08, None),
        (5.901, 0.67, (1.58547, 29.91)),
        (8.661, d4, None),
        (INF, 0.0, None),  # 5: stop
        (2.305, 1.2, (1.6405, 60.1)),
        (-7.691, 0.29, None),
        (-1.847, 0.67, (1.58547, 29.91)),
        (-4.782, d9, None),
        (INF, 0.4, (1.52308, 58.57)),  # 10
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7554748B2/embodiment-2")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

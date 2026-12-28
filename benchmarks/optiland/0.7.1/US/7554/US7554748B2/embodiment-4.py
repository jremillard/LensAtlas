"""US7554748B2/embodiment-4: zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 4.6. Optiland 0.7.1.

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
    1: (4.5, 2.8, 4.76, 4.44),
    2: (6.75, 3.8, 1.59, 5.73),
    3: (9.0, 4.6, 0.0, 7.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.52464e-03, -5.26442e-04, 1.60681e-04, -3.40622e-05),
    4: (0.0, -6.88161e-03, 4.7295e-04, -1.416056e-04, -2.16651e-06),
    6: (0.0, -5.66322e-03, 5.91466e-03, -2.71534e-03, 5.88739e-04),
    7: (0.0, -8.1015e-03, 2.04669e-02, -3.48009e-03, -1.45236e-03),
    8: (0.0, 4.85359e-02, 1.68766e-02, -9.59511e-03, -3.2613383e-04),
    9: (0.0, 6.25605e-02, 1.85125e-02, -1.0458e-02, 3.46141e-03),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (10.792, 0.4, (1.75398, 52.43)),  # 1
        (3.074, 1.17, None),
        (8.985, 0.68, (1.7552, 27.56)),
        (20.829, d4, None),
        (INF, 0.0, None),  # 5: stop
        (2.187, 1.27, (1.69673, 56.42)),
        (-18.339, 0.21, None),
        (-3.085, 0.68, (1.80518, 25.36)),
        (-15.12, d9, None),
        (INF, 0.4, (1.52308, 58.57)),  # 10
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7554748B2/embodiment-4")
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

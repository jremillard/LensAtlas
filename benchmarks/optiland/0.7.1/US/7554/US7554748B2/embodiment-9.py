"""US7554748B2/embodiment-9: zoom lens, 4 elements, 4.5 to 9 mm, f/3.1 to 4.6. Optiland 0.7.1.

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
    1: (4.5, 3.1, 5.38, 4.72),
    2: (6.75, 3.8, 2.06, 6.06),
    3: (9.0, 4.6, 0.4, 7.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.15509e-04, -5.85306e-05, -3.84747e-06, 3.76894e-07),
    2: (0.0, -6.72645e-04, 2.39301e-04, -5.40018e-05, 2.54959e-06),
    3: (0.0, -5.33959e-03, -8.49194e-04, 2.956397e-04, -4.52691e-05),
    4: (0.0, -9.03369e-03, 3.47341e-04, -9.08912e-05, -8.6698e-06),
    6: (0.0, -2.72684e-03, 1.34701e-03, -7.22203e-04, 1.45704e-04),
    7: (0.0, 1.8702e-03, 7.75791e-03, -3.17591e-03, 3.39316e-05),
    8: (0.0, 9.20738e-02, -1.78235e-02, 2.09071e-03, -6.75376e-04),
    9: (0.0, 9.40175e-02, -1.38981e-02, 4.30161e-03, -1.43722e-04),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (8.262, 0.4, (1.75397, 52.43)),  # 1
        (2.852, 0.96, None),
        (4.796, 0.78, (1.58547, 29.91)),
        (7.754, d4, None),
        (INF, 0.4, None),  # 5: stop
        (2.378, 1.49, (1.64049, 60.1)),
        (-6.079, 0.17, None),
        (-2.242, 0.6, (1.58547, 29.91)),
        (-14.286, d9, None),
        (INF, 0.4, (1.52308, 58.57)),  # 10
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7554748B2/embodiment-9")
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

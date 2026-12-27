"""US7974012B2/example-3: zoom lens, 17 elements, 18.4 to 102.5 mm, f/3.7 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d14, d20, d24, d31
    1: (18.4, 3.7, 1.79, 20.718, 2.032, 9.402, 38.399728),
    2: (54.0, 5.1, 23.037, 7.77, 6.185, 5.249, 56.889225),
    3: (102.5, 5.9, 34.787, 3.0, 7.782, 3.652, 67.198089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (23.2949, 2.55426e-06, -2.76351e-08, 2.3773e-11, -3.74852e-14),
    21: (-5.6845, -3.66407e-06, 2.99667e-08, 0.0, 0.0),
    28: (-0.0801, 1.1882e-05, 1.03377e-08, 1.69107e-11, -4.18115e-13),
}  # fmt: skip


def rows(d5, d14, d20, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (168.5241, 1.8, 1.84666),  # 1: stop
        (63.9191, 7.2344, 1.60311),
        (-300.0632, 0.1, None),
        (46.7411, 4.4, 1.6968),
        (136.3067, d5, None),  # 5
        (103.2719, 0.2, 1.55389),
        (90.0, 1.25, 1.83481),
        (11.9191, 5.6078, None),
        (-56.6965, 1.0, 1.83481),
        (30.5436, 0.3053, None),  # 10
        (21.3769, 5.4731, 1.84666),
        (-30.9544, 0.3, None),
        (-25.6945, 1.0, 1.83481),
        (127.3435, d14, None),
        (INF, 0.4, None),  # 15
        (26.9094, 1.0, 1.80518),
        (14.3402, 4.1, 1.5168),
        (-54.4001, 0.2, None),
        (28.1865, 2.777, 1.49782),
        (-48.6011, d20, None),  # 20
        (-42.8743, 1.0, 1.8061),
        (15.6173, 2.4, 1.84666),
        (61.0904, 3.0, None),
        (INF, d24, None),
        (-18.2298, 1.0, 1.48749),  # 25
        (-33.1351, 0.1, None),
        (53.1321, 5.8599, 1.58913),
        (-19.876, 0.5, None),
        (49.8623, 7.25, 1.48749),
        (-15.8905, 1.4, 1.801),  # 30
        (-831.522, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7974012B2/example-3")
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
            material=IdealMaterial(glass) if glass else "air",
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

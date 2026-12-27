"""US8498057B2/embodiment-3: zoom lens, 6 elements, 4.7 to 22.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12, d16; F/4 is assumed, no result depends on it
    1: (4.7, 4.0, 16.693, 2.88, 3.592, 0.589695),
    2: (10.3, 4.0, 5.667, 9.796, 2.924, 0.588592),
    3: (22.7, 4.0, 0.487, 22.853, 1.8, 0.585741),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.398e-05, -5.261e-06, 5.544e-07, -1.079e-08),
    4: (0.0, -3.253e-04, -4.045e-06, 4.373e-07, -1.304e-08),
    9: (0.0, -1.333e-03, 2.376e-05, -9.724e-06, 1.323e-07),
    10: (0.0, 3.975e-04, 2.326e-04, -3.45e-05, 2.229e-06),
    11: (0.0, 2.03e-04, 3.813e-06, -1.642e-08, 3.173e-09),
    12: (0.0, 6.001e-04, -1.21e-05, 5.22e-07, -3.568e-09),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-147.802, 0.7, (1.72916, 54.7)),  # 1
        (6.774, 1.698, None),
        (13.308, 2.021, (1.6355, 23.9)),
        (45.823, d4, None),
        (INF, 0.55, None),  # 5: stop
        (5.773, 2.487, (1.883, 40.8)),
        (-13.876, 0.6, (1.92286, 20.9)),
        (41.683, 0.1, None),
        (7.98, 1.0, (1.60641, 27.2)),
        (3.96, d10, None),  # 10
        (61.964, 1.791, (1.54358, 55.7)),
        (-11.489, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8498057B2/embodiment-3")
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

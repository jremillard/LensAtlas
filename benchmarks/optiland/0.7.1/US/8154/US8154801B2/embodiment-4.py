"""US8154801B2/embodiment-4: zoom lens, 11 elements, 1 to 4.5 mm, f/3.5 to 3.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d13, d16, d26
    1: (1.0, 3.5, 0.143, 1.955, 0.826, 0.239, 0.128622),
    2: (2.124, 3.609, 1.151, 0.948, 0.554, 0.501, 0.132672),
    3: (4.5, 3.812, 1.876, 0.222, 0.317, 0.748, 0.125976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -1.60838e-02, 4.03442e-02, 1.96911e-02, 7.81497e-02),
    13: (0.0, 4.69514e-02, 3.43842e-02, 1.96911e-02, -1.46431e-02),
    16: (0.0, 4.5066e-02, 8.55803e-03, -1.96911e-02, 6.06103e-02),
    19: (0.0, -2.32031e-02, 9.923e-03, 1.96911e-02, -2.45483e-02),
}  # fmt: skip


def rows(d5, d10, d13, d16, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (12.22554, 0.158735, (1.94595, 18)),  # 1
        (4.80954, 0.35169, (1.6968, 55.5)),
        (-35.31917, 0.02381, None),
        (3.10784, 0.276445, (1.883, 40.8)),
        (9.0305, d5, None),  # 5
        (75.93258, 0.095241, (1.90366, 31.3)),
        (1.2637, 0.229365, None),
        (-1.86544, 0.095853, (1.83481, 42.7)),
        (1.6072, 0.230113, (1.94595, 18)),
        (INF, d10, None),  # 10
        (INF, 0.238102, None),  # 11: stop
        (1.70215, 0.285722, (1.5247, 56.2)),
        (-5.22154, d13, None),
        (2.08834, 0.095629, (1.92286, 20.9)),
        (1.22931, 0.29949, (1.76802, 49.2)),  # 15
        (-3.56426, d16, None),
        (-15.28778, 0.159054, (1.58228, 29.5)),
        (1.01962, 0.896031, None),
        (2.66535, 0.348081, (1.5247, 56.2)),
        (-2.97199, 0.238653, None),  # 20
        (INF, 0.068256, (1.5168, 64.2)),
        (INF, 0.238102, None),
        (INF, 0.120638, (1.55232, 63.4)),
        (INF, 0.111114, None),
        (INF, 0.079367, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8154801B2/embodiment-4")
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

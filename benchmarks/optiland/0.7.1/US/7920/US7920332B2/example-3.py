"""US7920332B2/example-3: zoom lens, 10 elements, 1 to 5.18 mm, f/3.42 to 5.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d13, d16, d18, d20
    1: (1.0, 3.42, 0.078, 1.517, 0.906, 0.569, 0.621, 0.135755),
    2: (2.23, 4.4, 1.029, 0.71, 1.173, 1.294, 0.436, 0.135002),
    3: (5.18, 5.26, 1.98, 0.024, 1.666, 1.578, 0.345, 0.133732),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.2358, -3.62278e-02, -1.7137e-01, 3.61696e-01, -9.26748e-01),
    11: (-2.1529, -1.97512e-02, -7.1741e-03, -1.08141e-01, 0.0),
    16: (0.0, 1.20955e-01, 7.80125e-02, -3.96449e-02, 0.0),
    17: (0.0, 1.2275e-02, 3.7107e-03, -1.16457e-02, 0.0),
}  # fmt: skip


def rows(d3, d9, d13, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (3.0469, 0.136, (1.92286, 20.8)),  # 1
        (1.8692, 0.649, (1.835, 42.98)),
        (11.4399, d3, None),
        (4.9827, 0.136, (1.883, 40.8)),
        (0.8774, 0.363, None),  # 5
        (-5.0344, 0.097, (1.755, 52.3)),
        (1.7476, 0.106, None),
        (1.9185, 0.203, (1.92286, 20.8)),
        (10.8811, d9, None),
        (INF, 0.389, None),  # 10: stop
        (1.6133, 0.474, (1.61756, 63.37)),
        (-0.7767, 0.097, (1.5586, 45.2)),
        (-2.7909, d13, None),
        (-2.7184, 0.256, (1.883, 40.8)),
        (-1.0095, 0.087, (1.84666, 23.83)),  # 15
        (-6.5322, d16, None),
        (19.4175, 0.352, (1.618, 63.39)),
        (-2.023, d18, None),
        (INF, 0.161, (1.51633, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7920332B2/example-3")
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

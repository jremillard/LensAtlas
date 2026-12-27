"""US10126523B2/embodiment-3: zoom lens, 12 elements, 4.1 to 19.35 mm, f/3.62 to 5.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d14, d19, d22
    1: (4.1, 3.62, 0.3, 3.74, 5.19, 3.06, 2.68),
    2: (9.27, 4.8, 2.99, 1.58, 2.48, 2.73, 5.18),
    3: (19.35, 5.75, 5.67, 0.3, 0.09, 1.23, 7.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.88037e-04, -1.73403e-07, -1.05807e-07),
    6: (0.0, 9.29714e-05, 0.0, 0.0),
    7: (0.0, 2.44483e-03, 0.0, 0.0),
    8: (0.0, -1.0985e-03, 2.74774e-04, -2.71004e-05),
    12: (0.0, -1.00335e-03, 4.77786e-05, 0.0),
    15: (0.0, -6.49254e-04, 5.34648e-06, -1.70166e-07),
    22: (0.0, 8.18814e-04, 4.71103e-05, -4.48221e-06),
}  # fmt: skip


def rows(d6, d11, d14, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (15.075, 0.3, (2.00272, 19.3)),  # 1: stop
        (6.637, 1.0, None),
        (INF, 5.0, (2.10205, 16.8)),
        (INF, 0.1, None),
        (8.027, 1.52, (1.804, 46.6)),  # 5
        (-17.264, d6, None),
        (-6.787, 0.3, (1.85135, 40.1)),
        (5.218, 0.35, None),
        (-21.265, 0.3, (1.83481, 42.7)),
        (5.268, 0.9, (1.92286, 18.9)),  # 10
        (-23.349, d11, None),
        (6.845, 1.1, (1.4971, 81.6)),
        (-5.08, 0.3, (1.91082, 35.3)),
        (-11.554, d14, None),
        (15.525, 2.0, (1.55332, 71.7)),  # 15
        (-9.064, 0.1, None),
        (16.444, 2.3, (1.53775, 74.7)),
        (-6.913, 0.3, (2.00069, 25.5)),
        (-10.927, d19, None),
        (58.443, 1.2, (1.69895, 30.1)),  # 20
        (-7.437, 0.3, (1.9027, 31)),
        (9.142, d22, None),
        (INF, 0.25, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10126523B2/embodiment-3")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))

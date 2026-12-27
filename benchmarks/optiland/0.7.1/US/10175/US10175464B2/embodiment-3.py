"""US10175464B2/embodiment-3: zoom lens, 10 elements, 15.45 to 44.45 mm, f/3.61 to 6.44. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18, d20
    1: (15.45, 3.61, 24.71, 2.17, 5.77, 3.42, 0.58),
    2: (30.0, 4.94, 6.35, 3.59, 4.35, 14.96, 0.85),
    3: (44.45, 6.44, 1.0, 4.02, 3.92, 28.35, 0.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -2.1836e-05, -3.67913e-07, 6.03358e-09, -2.42983e-11, -9.24215e-14),
    4: (0.0, -5.40024e-05, -5.34986e-07, 9.19977e-09, -7.4316e-11, 1.1423e-13),
    13: (0.0, -1.03297e-04, 2.10649e-06, 6.16689e-08, 6.8057e-10, 0.0),
    14: (0.0, 4.90187e-05, 4.36912e-06, -1.96236e-08, 2.4963e-09, 0.0),
    17: (0.0, 1.70959e-04, 6.83812e-06, -5.07245e-07, 1.27632e-08, -1.2512e-10),
    18: (0.0, 2.09858e-04, 5.03379e-06, -3.3504e-07, 7.23831e-09, -6.01713e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18, d20):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (40.66, 1.5, (1.83481, 42.7)),  # 1
        (12.02, 7.25, None),
        (356.245, 2.24, (1.52996, 55.8)),
        (62.303, 0.2, None),
        (39.436, 1.96, (1.92286, 18.9)),  # 5
        (92.76, d6, None),
        (239.354, 1.45, (1.48749, 70.2)),
        (-46.805, 1.0, None),
        (12.924, 3.21, (1.804, 46.6)),
        (-74.515, 0.93, (1.85478, 24.8)),  # 10
        (25.021, 1.13, None),
        (INF, 2.27, None),  # 12: stop
        (69.188, 1.73, (1.58313, 59.4)),
        (-27.187, d14, None),
        (80.475, 0.7, (1.90043, 37.4)),  # 15
        (16.603, d16, None),
        (-41.245, 1.3, (1.58313, 59.4)),
        (-79.989, d18, None),
        (-154.971, 4.58, (1.497, 81.5)),
        (-25.142, d20, None),  # 20
        (INF, 10.91, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10175464B2/embodiment-3")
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
    # From surface 20, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[19:-1])
    )
print(json.dumps(out))

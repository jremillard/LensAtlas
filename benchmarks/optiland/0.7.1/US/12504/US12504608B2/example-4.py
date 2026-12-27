"""US12504608B2/example-4: zoom lens, 8 elements, 18.45 to 43.1 mm, f/4.1 to 6.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d4, d11, d13, d17
    1: (18.45, 4.1, 23.85, 1.1, 11.98, 11.85),
    2: (28.83, 5.1, 10.62, 1.74, 11.34, 20.48),
    3: (43.1, 6.44, 2.85, 2.42, 10.66, 32.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -8.42933e-06, 2.07057e-08, -3.39997e-09, 0.0, 0.0),
    14: (0.0, -5.60602e-04, 2.48288e-06, -4.37242e-08, 0.0, 0.0),
    15: (0.0, -4.60981e-04, 3.46057e-06, -3.85721e-08, 1.88701e-10, -7.21451e-14),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-252.461, 1.5, (1.72916, 54.1)),  # 1
        (15.797, 5.9, None),
        (18.0, 1.77, (1.86966, 20)),
        (20.885, d4, None),
        (89.653, 2.5, (1.53775, 74.7)),  # 5
        (-45.386, 0.93, None),
        (15.971, 1.78, (1.497, 81.5)),
        (47.272, 4.06, None),
        (INF, 3.42, None),  # 9: stop
        (21.807, 1.96, (1.61881, 63.9)),  # 10
        (-69.019, d11, None),
        (-46.391, 0.69, (1.84666, 23.8)),
        (40.56, d13, None),
        (-62.649, 1.8, (1.52996, 55.8)),
        (347.36, 1.6, None),  # 15
        (-984.11, 1.85, (1.84666, 23.8)),
        (-64.571, d17, None),
        (INF, 1.24, (1.51633, 64.1)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12504608B2/example-4")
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

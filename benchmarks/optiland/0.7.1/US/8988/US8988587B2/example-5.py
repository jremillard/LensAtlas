"""US8988587B2/example-5: zoom lens, 8 elements, 2.41 to 9.6 mm, f/1.24 to 2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d11, d15, d17
    1: (2.41, 1.24, 27.02, 12.27, 1.22, 2.98, 1.22),
    2: (3.27, 1.35, 16.26, 10.94, 1.19, 4.33, 1.22),
    3: (9.6, 2.44, 3.83, 1.21, 1.0, 14.24, 1.24),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    8: (-7.20745, -4.70154e-05, 0.0, -3.89672e-07, 0.0, 0.0),
    9: (0.0, -4.48156e-05, 0.0, -2.52365e-07, 0.0, 2.98682e-09),
}  # fmt: skip


def rows(d6, d7, d11, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (33.587, 1.05, (1.883, 40.8)),  # 1
        (11.68, 7.15, None),
        (-208.171, 0.75, (1.816, 46.6)),
        (11.507, 3.05, None),
        (14.924, 2.13, (2.10205, 16.8)),  # 5
        (23.246, d6, None),
        (INF, d7, None),  # 7: stop
        (19.056, 1.7, (1.72903, 54)),
        (48.713, 0.23, None),
        (12.724, 2.93, (1.83481, 42.7)),  # 10
        (-141.755, d11, None),
        (15.966, 0.7, (2.10205, 16.8)),
        (7.916, 1.43, None),
        (41.686, 1.54, (1.6516, 58.5)),
        (-17.827, d15, None),  # 15
        (62.66, 0.93, (1.755, 52.3)),
        (-94.62, d17, None),
        (INF, 2.24, (1.51633, 64.1)),
        (INF, 3.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8988587B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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

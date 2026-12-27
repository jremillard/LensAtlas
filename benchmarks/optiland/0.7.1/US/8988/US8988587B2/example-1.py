"""US8988587B2/example-1: zoom lens, 8 elements, 2.42 to 9.6 mm, f/1.24 to 2.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d11, d15
    1: (2.42, 1.24, 26.78, 10.66, 1.01, 1.5),
    2: (3.28, 1.36, 16.25, 9.52, 1.01, 2.64),
    3: (9.6, 2.34, 3.06, 1.17, 0.97, 11.03),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    8: (-4.86347, -3.83751e-05, 0.0, -8.23925e-07, 0.0, 0.0),
    9: (0.0, -3.5895e-05, 0.0, -7.62751e-07, 0.0, 6.23432e-09),
}  # fmt: skip


def rows(d6, d7, d11, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (34.22, 1.05, (1.883, 40.8)),  # 1
        (11.602, 7.26, None),
        (-194.256, 0.75, (1.804, 46.6)),
        (11.451, 2.89, None),
        (15.219, 2.09, (2.10205, 16.8)),  # 5
        (23.855, d6, None),
        (INF, d7, None),  # 7: stop
        (15.43, 1.8, (1.72903, 54)),
        (42.433, 0.23, None),
        (12.499, 3.18, (1.788, 47.4)),  # 10
        (-62.547, d11, None),
        (14.356, 0.7, (2.10205, 16.8)),
        (7.168, 1.27, None),
        (37.943, 1.54, (1.66672, 48.3)),
        (-17.888, d15, None),  # 15
        (-105.464, 0.83, (1.51633, 64.1)),
        (-37.259, 1.55, None),
        (INF, 2.24, (1.51633, 64.1)),
        (INF, 3.66, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8988587B2/example-1")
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

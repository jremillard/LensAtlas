"""US9170407B2/example-1: zoom lens, 9 elements, 4.62 to 52.64 mm, f/3.67 to 7.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d16, d18
    1: (4.62, 3.67, 0.34, 15.38, 3.6, 2.63),
    2: (24.52, 5.41, 11.69, 2.97, 5.72, 7.66),
    3: (52.64, 7.19, 15.2, 0.56, 16.24, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-206.794, 6.57153e-06, -6.93126e-09, 2.42994e-11),
    4: (-3193.43, -3.86449e-05, 3.74941e-07, -2.06972e-09),
    5: (-0.029878, 2.58045e-04, 1.93724e-06, 1.60099e-07),
    11: (-0.389688, -4.72376e-04, -2.12855e-06, 0.0),
    12: (-6.13957, 7.76455e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (17.262, 0.65, (1.84666, 23.8)),  # 1
        (13.278, 3.76, (1.59201, 67)),
        (-154.322, d3, None),
        (-121.831, 0.5, (1.88202, 37.2)),
        (5.695, 2.47, None),  # 5
        (-31.357, 0.3, (1.7725, 49.6)),
        (19.113, 0.05, None),
        (9.552, 1.31, (1.95906, 17.5)),
        (29.113, d9, None),
        (INF, -0.2, None),  # 10: stop
        (4.835, 1.45, (1.59201, 67)),
        (-13.14, 0.1, None),
        (3.868, 1.24, (1.58144, 40.8)),
        (53.705, 0.3, (2.001, 29.1)),
        (3.101, 1.34, None),  # 15
        (INF, d16, None),
        (10.66, 1.72, (1.60311, 60.6)),
        (92.498, d18, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.99, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9170407B2/example-1")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))

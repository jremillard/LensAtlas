"""US9170407B2/example-5: zoom lens, 9 elements, 4.62 to 68 mm, f/3.59 to 7.19. Optiland 0.7.1.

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
    1: (4.62, 3.59, 0.29, 15.7, 3.52, 3.35),
    2: (36.43, 5.54, 14.39, 2.41, 7.44, 8.5),
    3: (68.0, 7.19, 16.47, 0.55, 17.99, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (11.1058, 1.82234e-05, -4.44618e-08, 1.50183e-10),
    4: (-116.941, 1.80125e-04, -1.1455e-06, -2.24229e-08),
    5: (-0.355304, 1.27172e-03, -6.65481e-06, 1.53874e-06),
    11: (-1.07727, 1.49726e-04, 4.26719e-06, 0.0),
    12: (-1.56394, 1.48142e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (15.359, 0.65, (2.001, 29.1)),  # 1
        (11.937, 4.4, (1.55332, 71.7)),
        (-97.205, d3, None),
        (-25.618, 0.5, (1.88202, 37.2)),
        (6.529, 2.24, None),  # 5
        (203.305, 0.3, (1.7725, 49.6)),
        (11.956, 0.05, None),
        (7.802, 1.21, (2.10205, 16.8)),
        (13.953, d9, None),
        (INF, -0.2, None),  # 10: stop
        (4.81, 1.44, (1.59201, 67)),
        (-14.05, 0.1, None),
        (3.952, 1.18, (1.58144, 40.8)),
        (32.181, 0.3, (2.001, 29.1)),
        (3.155, 1.34, None),  # 15
        (INF, d16, None),
        (11.437, 1.68, (1.60311, 60.6)),
        (186.295, d18, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.01, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9170407B2/example-5")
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

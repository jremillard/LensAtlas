"""US9170407B2/example-2: zoom lens, 9 elements, 4.41 to 52.65 mm, f/3.67 to 7.19. Optiland 0.7.1.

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
    1: (4.41, 3.67, 0.33, 15.4, 3.55, 2.6),
    2: (26.2, 5.5, 13.24, 2.61, 5.32, 7.77),
    3: (52.65, 7.19, 16.41, 0.55, 15.7, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (211.834, 9.82232e-06, -1.68796e-08, 7.28713e-11),
    4: (-522.778, 2.8815e-04, -5.20263e-06, 2.784e-08),
    5: (0.241106, 5.12556e-04, 1.23025e-05, 2.98141e-07),
    11: (-0.0883597, -8.56019e-04, -1.44733e-05, 0.0),
    12: (-6.36725, 5.12214e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (18.024, 0.65, (1.84666, 23.8)),  # 1
        (13.567, 3.57, (1.61881, 63.9)),
        (-324.889, d3, None),
        (-72.744, 0.5, (1.88202, 37.2)),
        (6.109, 2.56, None),  # 5
        (-45.1, 0.3, (1.7725, 49.6)),
        (14.416, 0.05, None),
        (8.789, 1.34, (1.95906, 17.5)),
        (23.782, d9, None),
        (INF, -0.2, None),  # 10: stop
        (5.08, 1.39, (1.62263, 58.2)),
        (-14.894, 0.1, None),
        (3.791, 1.17, (1.51633, 64.1)),
        (12.488, 0.3, (2.001, 29.1)),
        (3.118, 1.34, None),  # 15
        (INF, d16, None),
        (10.576, 1.64, (1.60311, 60.6)),
        (58.426, d18, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.04, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9170407B2/example-2")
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

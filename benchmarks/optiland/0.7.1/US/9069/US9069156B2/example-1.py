"""US9069156B2/example-1: zoom lens, 13 elements, 5 to 208 mm, f/3.5 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d12, d19, d21, d24
    1: (5.0, 3.5, 0.78, 33.93, 11.32, 3.6, 5.56, 10.89),
    2: (12.64, 5.0, 13.96, 16.43, 4.43, 4.14, 5.69, 18.82),
    3: (208.0, 7.07, 59.59, 1.4, 0.0, 8.33, 27.38, 10.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.861394, 6.4351e-06, 4.28494e-07, -7.79572e-09, 2.62605e-10),
    14: (-3115240.0, 4.30164e-06, 5.58889e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (91.764, 1.8, (1.91082, 35.3)),  # 1
        (49.636, 4.38, (1.497, 81.5)),
        (-171.988, 0.18, None),
        (40.807, 3.01, (1.497, 81.5)),
        (126.402, d5, None),  # 5
        (157.21, 0.95, (1.883, 40.8)),
        (8.768, 4.76, None),
        (-35.634, 0.7, (1.7725, 49.6)),
        (30.47, 0.2, None),
        (17.427, 1.78, (1.95906, 17.5)),  # 10
        (65.831, d11, None),
        (INF, d12, None),  # 12: stop
        (10.728, 2.99, (1.55332, 71.7)),
        (-2789.552, 1.65, None),
        (24.031, 0.6, (1.7725, 49.62)),  # 15
        (11.205, 0.36, None),
        (15.956, 0.6, (2.001, 29.1)),
        (11.273, 2.37, (1.497, 81.5)),
        (-28.103, d19, None),
        (31.461, 0.7, (1.70154, 41.2)),  # 20
        (16.418, d21, None),
        (23.373, 2.76, (1.801, 35)),
        (-20.628, 0.6, (1.84666, 23.8)),
        (402.226, d24, None),
        (INF, 0.5, (1.51633, 64.1)),  # 25
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9069156B2/example-1")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
print(json.dumps(out))

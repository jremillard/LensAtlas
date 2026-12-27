"""US8988587B2/example-4: zoom lens, 9 elements, 2.42 to 10.7 mm, f/1.24 to 2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d13, d17
    1: (2.42, 1.24, 34.69, 10.92, 1.5, 1.5),
    2: (3.43, 1.39, 20.24, 9.68, 1.44, 2.79),
    3: (10.7, 2.33, 3.06, 1.18, 1.74, 10.99),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    10: (-11.819, -2.04456e-05, 0.0, -1.09308e-06, 0.0, 7.69985e-10),
    11: (-1620.44, -3.17622e-05, 0.0, -7.26374e-07, 0.0, 3.98578e-09),
}  # fmt: skip


def rows(d8, d9, d13, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (34.312, 1.05, (1.883, 40.8)),  # 1
        (18.318, 3.99, None),
        (58.741, 0.95, (1.883, 40.8)),
        (11.944, 4.18, None),
        (47.913, 0.75, (1.83481, 42.7)),  # 5
        (14.314, 1.52, None),
        (15.894, 2.53, (1.95906, 17.5)),
        (33.643, d8, None),
        (INF, d9, None),  # 9: stop
        (17.473, 2.03, (1.75501, 51.2)),  # 10
        (106.769, 0.23, None),
        (12.674, 3.32, (1.6779, 55.3)),
        (-43.334, d13, None),
        (18.385, 0.6, (1.95906, 17.5)),
        (7.08, 1.55, None),  # 15
        (23.495, 1.48, (1.762, 40.1)),
        (-28.853, d17, None),
        (-37.926, 0.68, (1.77347, 28.9)),
        (-29.531, 1.23, None),
        (INF, 2.24, (1.51633, 64.1)),  # 20
        (INF, 3.66, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8988587B2/example-4")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
print(json.dumps(out))

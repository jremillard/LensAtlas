"""US9069156B2/example-4: zoom lens, 13 elements, 4.42 to 208 mm, f/3.5 to 7.07. Optiland 0.7.1.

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
    1: (4.42, 3.5, 0.78, 35.95, 9.99, 2.98, 4.69, 10.8),
    2: (12.67, 5.0, 14.02, 17.16, 1.81, 4.99, 5.91, 18.21),
    3: (208.0, 7.07, 60.14, 1.31, 0.09, 8.58, 26.52, 10.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.0053, 1.06429e-05, 3.26152e-07, 9.58317e-09, 2.62605e-10),
    14: (-546043.0, -1.36233e-05, 1.09625e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (91.809, 1.8, (1.91082, 35.3)),  # 1
        (49.682, 5.14, (1.497, 81.5)),
        (-172.691, 0.18, None),
        (40.799, 3.19, (1.497, 81.5)),
        (125.399, d5, None),  # 5
        (264.824, 0.95, (1.883, 40.8)),
        (8.654, 4.75, None),
        (-34.29, 0.7, (1.7725, 49.6)),
        (29.514, 0.2, None),
        (17.261, 2.03, (1.95906, 17.5)),  # 10
        (68.338, d11, None),
        (INF, d12, None),  # 12: stop
        (10.682, 2.55, (1.55332, 71.7)),
        (-1301.722, 1.88, None),
        (25.419, 0.6, (1.7725, 49.6)),  # 15
        (11.168, 0.32, None),
        (15.838, 0.6, (2.0033, 28.3)),
        (11.699, 2.19, (1.497, 81.5)),
        (-26.225, d19, None),
        (27.27, 0.7, (1.91082, 35.3)),  # 20
        (16.857, d21, None),
        (22.14, 2.7, (1.7725, 49.6)),
        (-20.954, 0.6, (1.91082, 35.3)),
        (-323.774, d24, None),
        (INF, 0.5, (1.51633, 64.1)),  # 25
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9069156B2/example-4")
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

"""US7609456B2/table-1: zoom lens, 11 elements, 18.5 to 68 mm, f/4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d20
    1: (18.5, 4.0, 2.5, 24.49, 7.39, 39.442246),
    2: (35.08, 4.7, 21.0, 10.0, 5.0, 54.595267),
    3: (68.0, 5.7, 45.46, 2.0, 3.73, 72.102901),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -2.6595e-06, 0.0, 0.0),
    17: (0.0, 4.8429e-05, 2.8535e-07, -1.6386e-09),
}  # fmt: skip


def rows(d3, d9, d15, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (75.622, 2.0, (1.80518, 25.4)),  # 1
        (50.096, 7.74, (1.6968, 55.5)),
        (378.488, d3, None),
        (40.372, 1.4, (1.7725, 49.6)),
        (14.964, 6.26, None),  # 5
        (-193.508, 1.3, (1.7725, 49.6)),
        (16.38, 2.08, None),
        (18.223, 4.87, (1.84666, 23.8)),
        (44.373, d9, None),
        (INF, 1.5, None),  # 10: stop
        (39.754, 1.94, (1.50581, 60.6)),
        (-58.667, 0.22, None),
        (18.643, 4.69, (1.48749, 70.3)),
        (-72.867, 1.0, (1.8, 42.8)),
        (37.232, d15, None),  # 15
        (-50.229, 2.0, (1.52538, 56.3)),
        (-46.57, 2.58, None),
        (-41.07, 5.93, (1.62935, 59)),
        (-12.123, 1.2, (1.805, 25.4)),
        (-17.369, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7609456B2/table-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

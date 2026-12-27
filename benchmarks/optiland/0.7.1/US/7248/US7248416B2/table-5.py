"""US7248416B2/table-5: zoom lens, 16 elements, 12.3 to 34.66 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d14, d20, d27; F/4 is assumed, no result depends on it
    1: (12.3, 4.0, 34.57, 3.7, 7.7, 37.900959),
    2: (20.0, 4.0, 13.91, 8.01, 6.93, 45.761097),
    3: (34.66, 4.0, 2.5, 17.83, 2.2, 57.884912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.0737e-05, 2.4909e-08, -1.4887e-11, -2.5869e-15),
    6: (0.0, 3.2117e-05, -5.9408e-07, 1.1958e-10, -2.3576e-13),
    26: (0.0, -2.7122e-06, 1.7648e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (108.265, 1.7, (1.804, 46.6)),  # 1: stop
        (30.165, 1.03, None),
        (55.67, 1.5, (1.71741, 54.4)),
        (25.427, 12.23, None),
        (-70.612, 1.8, (1.67536, 57.1)),  # 5
        (48.166, 2.43, None),
        (46.386, 3.0, (1.84697, 23.9)),
        (159.463, d8, None),
        (46.552, 1.0, (1.80518, 25.4)),
        (38.847, 2.72, (1.48757, 70.3)),  # 10
        (-21079.764, 0.1, None),
        (24.607, 3.95, (1.5161, 63.2)),
        (-18.496, 1.0, (1.805, 33.3)),
        (-33.133, d14, None),
        (-33.406, 2.4, (1.84691, 23.8)),  # 15
        (-11.731, 1.0, (1.79706, 44)),
        (397.757, 0.39, None),
        (-105.116, 1.0, (1.804, 46.6)),
        (52.163, 1.9, (1.54642, 46.3)),
        (-250.221, d20, None),  # 20
        (-541.821, 3.53, (1.56907, 71.3)),
        (-18.581, 0.1, None),
        (-23.884, 4.48, (1.48749, 70.2)),
        (-12.445, 1.0, (1.80518, 25.4)),
        (-28.671, 0.1, None),  # 25
        (231.912, 2.88, (1.75001, 52.9)),
        (-46.797, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7248416B2/table-5")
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

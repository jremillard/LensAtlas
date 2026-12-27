"""US7301711B2/table-5: zoom lens, 18 elements, 16.48 to 48.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d17, d23, d31; F/4 is assumed, no result depends on it
    1: (16.48, 4.0, 3.1, 22.5, 6.17, 39.11724),
    2: (29.61, 4.0, 16.99, 9.55, 3.2, 53.830617),
    3: (48.5, 4.0, 37.9, 4.1, 2.0, 65.500857),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.2012e-05, -1.683e-08, 2.9206e-11),
    20: (0.0, -4.646e-07, 4.9779e-09, 2.3052e-11),
    29: (0.0, -1.6478e-05, -1.2918e-08, -2.3672e-11),
}  # fmt: skip


def rows(d5, d17, d23, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (179.232, 2.4, (1.84666, 23.8)),  # 1: stop
        (91.109, 5.8, (1.713, 53.9)),
        (415.826, 0.2, None),
        (70.179, 4.48, (1.7725, 49.6)),
        (137.204, d5, None),  # 5
        (64.415, 0.1, (1.527, 43.7)),
        (50.453, 1.5, (1.83481, 42.7)),
        (14.374, 4.9, None),
        (70.866, 1.3, (1.83481, 42.7)),
        (34.761, 2.69, None),  # 10
        (-117.315, 1.3, (1.835, 42.7)),
        (55.24, 0.11, None),
        (28.549, 3.6, (1.72856, 28.7)),
        (-68.326, 1.56, None),
        (-26.289, 1.2, (1.80399, 46.6)),  # 15
        (57.123, 2.98, (1.805, 25.4)),
        (-59.459, d17, None),
        (72.249, 3.0, (1.497, 81.6)),
        (-2125.705, 0.2, None),
        (30.408, 8.3, (1.58636, 60.9)),  # 20
        (-54.693, 3.21, None),
        (-27.226, 1.3, (1.834, 37.2)),
        (163.995, d23, None),
        (47.752, 7.13, (1.497, 81.6)),
        (-36.91, 0.2, None),  # 25
        (80.484, 4.94, (1.48749, 70.2)),
        (-55.224, 1.26, (1.80518, 25.4)),
        (-606.968, 3.53, None),
        (-2231.16, 0.2, (1.52972, 42.7)),
        (-143.173, 3.08, (1.7725, 49.6)),  # 30
        (-56.177, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7301711B2/table-5")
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

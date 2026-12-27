"""US7248416B2/table-3: zoom lens, 18 elements, 12.3 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d11, d16, d22, d30; F/4 is assumed, no result depends on it
    1: (12.3, 4.0, 28.88, 3.12, 12.39, 37.894228),
    2: (18.0, 4.0, 15.13, 6.36, 9.15, 44.275905),
    3: (34.5, 4.0, 2.74, 13.31, 2.2, 63.250181),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -3.4238e-05, -7.1547e-09, -1.0324e-10),
    9: (0.0, -7.7559e-07, -4.5921e-08, 2.4198e-11),
    28: (0.0, -2.3297e-05, 1.9028e-09, 1.4837e-10),
}  # fmt: skip


def rows(d11, d16, d22, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (472.11, 2.55, (1.805, 39.1)),  # 1: stop
        (-1687.632, 0.2, None),
        (71.142, 2.0, (1.804, 46.6)),
        (18.101, 6.76, None),
        (40.578, 2.2, (1.52538, 56.3)),  # 5
        (19.0, 9.72, None),
        (380.093, 1.8, (1.7725, 49.9)),
        (21.914, 0.2, (1.52972, 42.7)),
        (21.914, 0.5, None),
        (21.732, 4.33, (1.601, 37.9)),  # 10
        (188.578, d11, None),
        (40.496, 1.2, (1.84666, 23.8)),
        (16.523, 3.34, (1.54256, 46.7)),
        (-53.591, 5.83, None),
        (29.502, 2.98, (1.55205, 46.3)),  # 15
        (-42.055, d16, None),
        (-60.277, 2.02, (1.80518, 25.4)),
        (-16.901, 1.1, (1.804, 46.6)),
        (69.174, 0.85, None),
        (-37.477, 1.1, (1.75695, 42.2)),  # 20
        (19.81, 2.06, (1.80518, 25.4)),
        (-174.266, d22, None),
        (34.447, 4.64, (1.497, 81.6)),
        (-23.203, 0.1, None),
        (726.371, 5.25, (1.48749, 70.2)),  # 25
        (-15.244, 1.2, (1.835, 29.1)),
        (69.568, 0.74, None),
        (190.169, 0.1, (1.52972, 42.7)),
        (190.169, 4.26, (1.48749, 70.2)),
        (-21.27, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7248416B2/table-3")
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

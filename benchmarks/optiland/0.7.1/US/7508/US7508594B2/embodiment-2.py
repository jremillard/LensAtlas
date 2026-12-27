"""US7508594B2/embodiment-2: zoom lens, 19 elements, 12.3 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d10, d15, d21, d30; F/4 is assumed, no result depends on it
    1: (12.3, 4.0, 26.39, 3.03, 14.17, 37.901071),
    2: (18.01, 4.0, 13.76, 6.86, 10.34, 43.58194),
    3: (34.5, 4.0, 2.5, 15.01, 2.2, 61.253397),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -3.5544e-05, -2.7224e-08, -1.9752e-11),
    7: (0.0, 6.4089e-06, 3.4632e-08, 1.7295e-10),
    28: (0.0, -2.4048e-05, -2.3473e-08, 1.7971e-11),
}  # fmt: skip


def rows(d10, d15, d21, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (598.572, 2.88, (1.53172, 48.9)),  # 1: stop
        (-598.572, 0.2, None),
        (80.29, 2.0, (1.804, 46.6)),
        (18.158, 5.78, None),
        (30.961, 2.2, (1.52538, 56.3)),  # 5
        (17.5, 11.18, None),
        (208.181, 0.2, (1.52972, 42.7)),
        (102.44, 1.5, (1.804, 46.6)),
        (24.291, 5.6, (1.71736, 29.5)),
        (90.685, d10, None),  # 10
        (60.821, 1.2, (1.84666, 23.8)),
        (17.218, 3.52, (1.54072, 47.2)),
        (-59.294, 1.25, None),
        (24.832, 3.01, (1.59551, 39.2)),
        (-49.682, d15, None),  # 15
        (-81.614, 2.02, (1.80518, 25.4)),
        (-19.812, 1.1, (1.804, 46.6)),
        (86.641, 0.8, None),
        (-37.35, 1.1, (1.7859, 44.2)),
        (13.396, 3.09, (1.8061, 33.3)),  # 20
        (-237.163, d21, None),
        (35.712, 5.63, (1.497, 81.6)),
        (-16.243, 1.2, (1.834, 37.2)),
        (-21.456, 0.1, None),
        (227.248, 4.86, (1.497, 81.6)),  # 25
        (-19.929, 1.0, (1.8061, 33.3)),
        (103.85, 0.98, None),
        (-620.276, 0.1, (1.52972, 42.7)),
        (-620.276, 3.56, (1.48749, 70.2)),
        (-26.123, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7508594B2/embodiment-2")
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

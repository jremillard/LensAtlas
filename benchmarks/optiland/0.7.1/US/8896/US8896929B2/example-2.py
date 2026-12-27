"""US8896929B2/example-2: zoom lens, 13 elements, 1 to 1.8 mm, f/1.61 to 1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d10, d13, d15, d22, d28
    1: (1.0, 1.61, 1.2005, 1.0076, 0.2256, 0.2869, 0.0102, 0.00025),
    2: (1.342, 1.76, 0.6492, 0.826, 0.1457, 0.6479, 0.4621, 0.000258),
    3: (1.8, 1.89, 0.2945, 0.2547, 0.2263, 1.1025, 0.8529, 0.000265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.85967, 1.47046e-03, 1.52715e-02, -5.6539e-04, 3.76739e-04),
    4: (0.01161, -1.23694e-02, 1.52645e-02, 6.00972e-03, -1.92719e-04),
}  # fmt: skip


def rows(d6, d10, d13, d15, d22, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (2.0221, 0.1763, (1.71299, 53.87)),  # 1: stop
        (1.3133, 0.2991, None),
        (2.2259, 0.1011, (1.53039, 55.25)),
        (1.303, 0.5548, None),
        (-3.0992, 0.0788, (1.48749, 70.23)),  # 5
        (3.0992, d6, None),
        (-31.1628, 0.2523, (1.834, 37.16)),
        (-4.4861, 0.0151, None),
        (3.0715, 0.203, (1.834, 37.16)),
        (24.0709, d10, None),  # 10
        (2.483, 0.3946, (1.51633, 64.14)),
        (-2.483, 0.0709, (1.68893, 31.07)),
        (3.5058, d13, None),
        (3.3997, 0.2526, (1.834, 37.16)),
        (-4.5295, d15, None),  # 15
        (1.7595, 0.0633, (1.84666, 23.78)),
        (1.1299, 0.3127, None),
        (-0.8721, 0.0662, (1.84666, 23.78)),
        (2.3465, 0.4042, (1.62041, 60.29)),
        (-1.3349, 0.0101, None),  # 20
        (10.0107, 0.3257, (1.80518, 25.42)),
        (-2.2438, d22, None),
        (3.7228, 0.3154, (1.6779, 55.34)),
        (-4.7154, 0.5131, None),
        (INF, 1.2126, (1.51633, 64.14)),  # 25
        (INF, 0.0, None),
        (INF, 0.1617, (1.45858, 67.6)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896929B2/example-2")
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

"""US10634878B2/data-5: zoom lens, 11 elements, 15.4 to 58 mm, f/2.06 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d10, d16, d20, d22
    1: (15.4, 2.06, 0.93, 19.9, 2.13, 3.09, 7.15, 8.55),
    2: (29.9, 3.5, 10.03, 10.0, 0.36, 4.75, 18.07, 6.41),
    3: (58.0, 5.0, 19.66, 1.76, 0.6, 6.33, 32.44, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.70312e-05, 1.81565e-07, 3.61239e-11),
    7: (0.0, -2.62482e-05, 2.54496e-07, -1.73565e-11),
    11: (0.0, -3.12027e-05, 4.12187e-08, 5.8029e-10),
    12: (0.0, 1.75769e-05, 1.77088e-07, 0.0),
    20: (0.0, 2.36822e-05, -2.76179e-08, 6.96926e-10),
    22: (0.0, 7.98026e-05, -2.19269e-07, 1.127e-09),
}  # fmt: skip


def rows(d3, d9, d10, d16, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (53.363, 1.2, (1.92286, 18.9)),  # 1
        (39.151, 4.0, (1.804, 46.6)),
        (565.753, d3, None),
        (-1047.94, 0.85, (1.883, 40.8)),
        (15.92, 5.58, None),  # 5
        (-116.623, 1.0, (1.59349, 67)),
        (28.424, 0.3, None),
        (22.099, 2.77, (1.89286, 20.4)),
        (63.415, d9, None),
        (INF, d10, None),  # 10: stop
        (15.387, 4.72, (1.804, 46.6)),
        (-99.467, 0.2, None),
        (21.029, 3.0, (1.883, 40.8)),
        (-59.848, 0.6, (2.00069, 25.5)),
        (11.045, 3.0, None),  # 15
        (INF, d16, None),
        (41.297, 2.2, (1.804, 46.6)),
        (-26.211, 2.77, None),
        (-73.189, 0.7, (1.57501, 41.5)),
        (24.205, d20, None),  # 20
        (-31.505, 3.2, (1.5316, 55.8)),
        (-15.599, d22, None),
        (INF, 1.33, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10634878B2/data-5")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))

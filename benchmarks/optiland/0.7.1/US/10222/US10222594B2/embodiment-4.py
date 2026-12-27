"""US10222594B2/embodiment-4: zoom lens, 19 elements, 15.28 to 130.97 mm, f/3.67 to 6.3. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d28, d31, d33, d35
    1: (15.28, 3.67, 0.7, 20.09, 2.85, 3.7, 2.55, 6.46, 3.09, 5.02),
    2: (44.53, 5.67, 16.87, 6.9, 4.8, 1.76, 2.93, 6.08, 0.18, 25.0),
    3: (130.97, 6.3, 41.58, 1.79, 6.52, 0.04, 0.56, 8.46, 1.22, 30.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.58937e-06, -1.95268e-08, -3.41621e-11, 2.63094e-13),
    27: (0.0, 1.27786e-04, -1.34741e-07, 1.49999e-09, -1.87239e-11),
}  # fmt: skip


def rows(d5, d13, d19, d22, d28, d31, d33, d35):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (72.288, 0.8, (1.90366, 31.3)),  # 1
        (42.375, 6.15, (1.497, 81.5)),
        (449.226, 0.15, None),
        (44.172, 5.03, (1.60311, 60.6)),
        (268.446, d5, None),  # 5
        (95.003, 0.8, (1.8515, 40.8)),
        (11.663, 5.2, None),
        (-36.717, 0.7, (1.816, 46.6)),
        (29.723, 0.15, None),
        (27.029, 4.49, (1.85478, 24.8)),  # 10
        (-22.072, -0.14, None),
        (-21.609, 0.65, (1.83481, 42.7)),
        (-290.245, d13, None),
        (INF, 1.0, None),  # 14: stop
        (18.501, 1.61, (1.56384, 60.7)),  # 15
        (143.057, 0.51, None),
        (14.062, 0.9, (2.001, 29.1)),
        (10.124, 4.02, (1.497, 81.5)),
        (-354.111, d19, None),
        (-28.966, 1.69, (1.90366, 31.3)),  # 20
        (-13.305, 0.5, (1.6968, 55.5)),
        (38.632, d22, None),
        (23.532, 3.07, (1.58913, 61.1)),
        (-24.593, 0.8, (1.84666, 23.8)),
        (508.567, 0.76, None),  # 25
        (17.126, 2.93, (1.58313, 59.4)),
        (-84.305, 0.17, None),
        (INF, d28, None),
        (95.836, 1.63, (1.76182, 26.5)),
        (-1029.176, 1.59, (1.6968, 55.5)),  # 30
        (15.8, d31, None),
        (-31.845, 0.65, (1.713, 53.9)),
        (-76.964, d33, None),
        (27.717, 3.5, (1.48749, 70.2)),
        (232.654, d35, None),  # 35
        (INF, 1.0, (1.544, 60)),
        (INF, 2.07, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10222594B2/embodiment-4")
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
print(json.dumps(out))

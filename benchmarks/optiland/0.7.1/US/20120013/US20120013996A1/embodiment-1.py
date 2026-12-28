"""US20120013996A1/embodiment-1: zoom lens, 14 elements, 8.05 to 15.14 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d10, d27
    1: (8.05, 4.12, 20.89, 40.25),
    2: (11.85, 4.12, 9.25, 49.58),
    3: (15.14, 4.12, 3.89, 57.66),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    9: (0.0, -6.64162e-06, 2.58871e-08, -8.99837e-10, 1.12233e-11, -5.07106e-14),
}


def rows(d10, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (59.84, 2.5, (1.804, 46.6)),  # 1
        (17.282, 14.64, None),
        (129.723, 1.61, (1.59282, 68.6)),
        (21.61, 6.44, None),
        (-86.935, 1.36, (1.59282, 68.6)),  # 5
        (31.102, 0.15, None),
        (22.525, 7.45, (1.80518, 25.4)),
        (-110.226, 5.82, None),
        (-31.089, 1.2, (1.85135, 40.1)),
        (-844.34, d10, None),  # 10
        (INF, 1.46, None),
        (43.413, 1.62, (1.883, 40.8)),
        (-94.26, 1.85, None),
        (INF, 1.7, None),  # 14: stop
        (-19.292, 0.75, (1.883, 40.8)),  # 15
        (32.493, 3.22, (1.51823, 58.9)),
        (-20.261, 0.2, None),
        (194.716, 4.25, (1.48749, 70.2)),
        (-12.377, 0.8, (1.883, 40.8)),
        (-27.182, 0.2, None),  # 20
        (712.893, 3.28, (1.5927, 35.3)),
        (-21.62, 0.35, None),
        (-60941.798, 0.93, (1.834, 37.2)),
        (28.231, 4.77, (1.497, 81.5)),
        (-34.279, 0.2, None),  # 25
        (-80910.795, 1.68, (1.48749, 70.2)),
        (-87.072, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20120013996A1/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

"""US7489449B2/table-1: zoom lens, 11 elements, 16.76 to 26.72 mm, f/2.2 to 2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d10, d12, d14, d22, d24
    1: (16.76, 2.2, 20.08, 22.29, 1.31, 33.5, 0.536799),
    2: (21.17, 2.48, 9.77, 23.11, 2.2, 39.18, 0.434204),
    3: (26.72, 2.81, 2.25, 22.23, 3.53, 45.56, 0.287768),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    15: (-1.0, -1.0471568e-04, -4.3620137e-05, -3.5084393e-06, -8.9583417e-08, 7.611776e-09, 1.2664597e-09, 1.2929374e-10, 1.0846301e-11, 5.0629956e-13, -6.358624e-14, -2.1857224e-14, -3.3387951e-15, -2.5030973e-16, -1.7200227e-17, 8.8322444e-18, 2.0826063e-21, 2.4986267e-37, 3.9921875e-38),
    16: (-1.0, -7.5836214e-05, 5.1552071e-06, -2.6776992e-06, 8.4726801e-09, 1.2869468e-08, 1.0715066e-09, -1.224544e-11, -1.4783182e-11, -2.2041223e-12, -1.3456856e-13, 1.7775463e-14, 6.7404111e-15, 4.9499512e-16, -1.0245881e-16, -9.0115329e-19, -8.7157272e-33, -7.3577881e-38, -1.0839844e-38),
}  # fmt: skip


def rows(d10, d12, d14, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (57.768, 5.75, (1.5168, 64.2)),  # 1: stop
        (279.923, 0.5, None),
        (37.258, 1.6, (1.72916, 54.7)),
        (20.522, 5.38, None),
        (86.667, 1.4, (1.834, 37.2)),  # 5
        (23.161, 3.96, None),
        (192.598, 3.76, (1.84666, 23.8)),
        (-55.214, 0.2, None),
        (-54.758, 1.3, (1.6779, 55.3)),
        (40.714, d10, None),  # 10
        (46.269, 3.64, (1.60562, 43.7)),
        (-161.878, d12, None),
        (24.141, 4.16, (1.6779, 50.7)),
        (-57.971, d14, None),
        (263.912, 1.5, (1.68893, 31.1)),  # 15
        (18.486, 2.94, None),
        (-24.482, 1.2, (1.80518, 25.4)),
        (1368.571, 0.15, None),
        (1886.868, 3.19, (1.56384, 60.7)),
        (-30.448, 0.33, None),  # 20
        (209.015, 5.18, (1.6393, 44.9)),
        (-20.541, d22, None),
        (INF, 3.0, (1.48749, 70.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489449B2/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

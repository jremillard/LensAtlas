"""US7307797B2/embodiment-7: zoom lens, 12 elements, 4.92 to 47.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d27; F/4 is assumed, no result depends on it
    1: (4.92, 4.0, 1.5464, 16.3815, 4.6854, 7.7435, 0.938289),
    2: (15.29, 4.0, 9.1215, 5.8973, 7.5676, 15.3457, 0.90387),
    3: (47.23, 4.0, 17.0304, 1.29, 17.2043, 10.3157, 0.945909),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.6874, 3.3858e-04, 2.177e-06, 2.36e-07, -6.3699e-09),
    18: (0.0, -4.0324e-04, -3.0211e-06, -7.9683e-07, 2.6957e-08),
    21: (-0.66488, -8.4504e-06, 6.5101e-07, 6.6053e-09, -1.0698e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (35.978, 0.86, (1.84666, 23.78)),  # 1
        (21.193, 4.042, (1.48749, 70.45)),
        (INF, 0.129, None),
        (21.418, 2.666, (1.7725, 49.65)),
        (83.587, d5, None),  # 5
        (83.587, 0.559, (1.83481, 42.72)),
        (5.332, 3.013, None),
        (INF, 3.87, (1.62299, 58.17)),
        (INF, 3.87, (1.62299, 58.17)),
        (INF, 0.3716, None),  # 10
        (-13.762, 0.6192, (1.60602, 57.44)),
        (16.681, 0.2641, None),
        (39.29, 1.72, (1.84666, 23.78)),
        (-20.706, d14, None),  # 14: stop
        (INF, 1.548, None),  # 15
        (8.322, 1.72, (1.8061, 40.73)),
        (117.23, 2.121, None),
        (9.757, 1.72, (1.66547, 55.18)),
        (-11.523, 0.516, (1.80518, 25.46)),
        (6.08, d20, None),  # 20
        (9.946, 1.462, (1.51443, 63.28)),
        (26.945, d22, None),
        (12.405, 1.978, (1.6968, 55.48)),
        (-12.405, 0.516, (1.7552, 27.52)),
        (-23.164, 0.43, None),  # 25
        (INF, 0.774, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7307797B2/embodiment-7")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

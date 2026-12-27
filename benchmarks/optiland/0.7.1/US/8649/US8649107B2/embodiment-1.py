"""US8649107B2/embodiment-1: zoom lens, 8 elements, 18.54 to 34.91 mm, f/4.02 to 5.57. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d12, d14
    1: (18.54, 4.02, 16.948, 4.073, 3.02),
    2: (26.99, 4.82, 7.167, 4.275, 8.677),
    3: (34.91, 5.57, 2.2, 4.503, 13.783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.79419, 3.81845e-05, 2.99418e-07, -2.30212e-09, 1.63655e-11),
    7: (0.0, -9.79921e-05, -5.69592e-07, -1.2523e-08, -4.32235e-10),
    8: (0.0, 1.77946e-04, -1.87836e-06, 3.9585e-08, -1.20856e-09),
    13: (0.0, -3.32129e-05, 4.01741e-07, -1.21777e-08, 2.32587e-10),
}  # fmt: skip


def rows(d5, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (69.813, 1.0, (1.883, 40.8047)),  # 1
        (13.862, 0.1, (1.517, 49.9592)),
        (12.769, 4.004, None),
        (16.57, 1.611, (1.92286, 20.88)),
        (24.778, d5, None),  # 5
        (INF, 0.6, None),  # 6: stop
        (9.981, 2.39, (1.61881, 63.8544)),
        (-24.818, 1.98, None),
        (217.037, 1.039, (1.74077, 27.76)),
        (9.893, 2.279, None),  # 10
        (-47.693, 1.938, (1.63854, 55.4487)),
        (-10.545, d12, None),
        (-17.478, 1.0, (1.75501, 51.1567)),
        (-173.166, d14, None),
        (-21723.8, 1.853, (1.7552, 27.53)),  # 15
        (-74.244, 13.165, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8649107B2/embodiment-1")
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

"""US9423599B2/example-5: zoom lens, 10 elements, 1 to 1.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 120.516
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d8, d20, d22; F/4 is assumed, no result depends on it
    1: (1.0, 4.0, 1.25, 0.908, 0.084, 1.53, 0.000485),
    2: (1.28, 4.0, 0.67, 0.842, 0.191, 1.726, 0.000311),
    3: (1.5, 4.0, 0.403, 0.717, 0.288, 1.844, 0.000083),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (0.70862, 4.24969e-01, 2.332e-01, 9.83826e-02, -3.69386e+00, 8.16787e+00, -8.40971e+00, 4.96637e+00, -2.56097e+00, 1.8113e+00, -7.01923e-01, -3.1318e-01, 3.61467e-01, -8.6519e-02),
    2: (5.30089, 4.25593e-01, 1.47667e-01, -4.47129e-02, -1.37843e+00, 1.47021e+00, 6.9086e-01, -2.94357e-01, -3.30277e+00, 3.27768e+00, 9.69386e-01, -2.91857e+00, 1.53508e+00, -2.62269e-01),
}  # fmt: skip


def rows(d4, d6, d8, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-1.967, 0.235, (1.491, 57.58)),  # 1: stop
        (-3.09, 0.686, None),
        (-3.747, 0.077, (1.4875, 70.23)),
        (1.233, d4, None),
        (2.506, 0.221, (1.834, 37.16)),  # 5
        (-26.254, d6, None),
        (1.146, 0.228, (1.6031, 60.64)),
        (-9.631, d8, None),
        (-4.981, 0.047, (1.5174, 52.43)),
        (0.79, 0.058, None),  # 10
        (1.524, 0.14, (1.7725, 49.6)),
        (-3.956, 0.024, None),
        (-1.703, 0.047, (1.8052, 25.42)),
        (1.469, 0.054, None),
        (1.278, 0.284, (1.4875, 70.23)),  # 15
        (2.524, 0.174, None),
        (91.473, 0.121, (1.6584, 50.88)),
        (-1.669, 0.008, None),
        (3.604, 0.13, (1.623, 58.16)),
        (-3.191, d20, None),  # 20
        (INF, 0.045, (1.4875, 70.23)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9423599B2/example-5")
    lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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

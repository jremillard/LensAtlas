"""US7554748B2/embodiment-8: four-element zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = {  # focal length, F-number, half field, d4, d9
    1: (4.5, 3.2, 32.0, 4.76, 4.84),
    2: (6.75, 4.1, 22.5, 2.05, 6.37),
    3: (9.0, 5.0, 17.5, 0.7, 7.9),
}

ASPHERES = {  # K, A4, A6, A8, A10
    1: (0, 1.15675e-02, -1.16425e-04, -3.24721e-05, 0),
    2: (0, 7.47586e-04, 3.00777e-03, -1.37112e-04, 0),
    3: (0, -3.50463e-02, -5.53384e-04, 3.35231e-04, -1.33377e-05),
    4: (0, -3.23489e-02, 3.34311e-04, 2.88355e-04, -2.43154e-05),
    6: (0, -2.09496e-03, 8.67809e-04, -2.62228e-04, 0),
    7: (0, 2.32639e-02, -3.93391e-03, -1.51304e-03, 0),
    8: (0, 1.1557e-01, -4.823e-02, 1.327e-02, -3.08836e-03),
    9: (0, 1.0723e-01, -2.475e-02, 7.96645e-03, -9.37044e-04),
}


def rows(d4, d9):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 11."""
    return [
        (-21.628, 0.4, (1.6583, 57.26)),
        (4.137, 1.03, None),
        (4.686, 0.49, (1.80518, 25.36)),
        (6.332, d4, None),
        (INF, 0.4, None),
        (2.242, 1.54, (1.65113, 55.89)),
        (-10.049, 0.24, None),
        (-3.334, 0.4, (1.84666, 23.62)),
        (-18.833, d9, None),
        (INF, 0.4, (1.52308, 58.57)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7554748B2/embodiment-8")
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
            is_stop=i == 5,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for n, (focal, f_number, angle, *spaces) in POSITIONS.items():
    out[f"f_{n}"] = value(build(rows(*spaces), focal / f_number, angle).paraxial.f2())
print(json.dumps(out))

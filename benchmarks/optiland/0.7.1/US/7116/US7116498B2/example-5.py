"""Ultra wide projection lens with a curved mirror, 4 mm, F/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-8.07721, 0.0, 0.0, 0.0, 0.0),
    3: (-8.07974, -3.67539e-10, 7.4765e-15, -4.70348e-20, 1.08528e-25),
    4: (-8.07721, 0.0, 0.0, 0.0, 0.0),
    8: (-0.68911, 2.73512e-06, 1.11794e-09, 3.68257e-13, 1.66269e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -70.0, "mirror"),  # 1
    (-666.778, -15.0, 1.5251),
    (-239.728, 15.0, "mirror"),
    (-666.778, 510.571, None),
    (71.96, 31.0, 1.84793),  # 5
    (100.575, 0.7, None),
    (93.726, 8.0, 1.5251),
    (30.358, 22.248, None),
    (-103.029, 4.265, 1.7985),
    (58.306, 17.598, None),  # 10
    (-44.33, 14.8, 1.74804),
    (-52.627, 7.609, None),
    (598.125, 14.0, 1.79149),
    (-135.161, 13.772, None),
    (86.164, 16.8, 1.7702),  # 15
    (290.784, 15.49, None),
    (-522.081, 11.0, 1.56202),
    (47.385, 1.59, None),
    (50.43, 10.0, 1.49864),
    (-90.566, 31.67, None),  # 20
    (INF, 4.107, None),
    (-47.047, 3.227, 1.51212),
    (-76.775, 1.509, None),
    (57.904, 2.559, 1.57718),
    (36.179, 9.88, None),  # 25
    (-357.091, 8.767, 1.497),
    (-22.139, 0.5, None),
    (-22.25, 2.559, 1.8061),
    (-43.625, 11.202, None),
    (375.797, 8.203, 1.497),  # 30
    (-59.342, 0.107, None),
    (83.57, 9.268, 1.497),
    (-85.37, 12.0, None),
    (INF, 27.0, 1.84666),
    (INF, 21.0, 1.84666),  # 35
    (INF, 2.0, 1.5168),
    (INF, 1.1, 1.5168),
    (INF, 0.1726439, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116498B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

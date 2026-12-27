"""US11372201B2/example-3: 11-element telephoto lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, glass
    (133.448, 4.39, (1.59349, 67)),
    (245.324, 9.88, None),
    (54.814, 10, (1.43875, 94.7)),
    (-294.426, 8.61, None),
    (59.825, 5.12, (1.43875, 94.7)),
    (631.348, 1.04, None),
    (-254.244, 1.3, (1.741, 52.6)),
    (50.472, 73.9, None),
    (64.215, 1.81, (1.497, 81.5)),
    (103.624, 2.1, None),
    (INF, 5, None),
    (-63.723, 1, (1.91082, 35.3)),
    (87.812, 3, (1.738, 32.3)),
    (-56.968, 11.15, None),
    (115.364, 3.17, (1.738, 32.3)),
    (-37.33, 2.45, (1.497, 81.5)),
    (180.804, 0.79, None),
    (-66.872, 1.38, (1.91082, 35.3)),
    (79.176, 2.11, None),
    (-814.769, 1.89, (1.48749, 70.2)),
    (-67.269, 178.41, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11372201B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 11,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 582 / 11.31)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(D, is_primary=True)

y, u = lens.paraxial.marginal_ray()  # y[-2], u[-2]: at and after surface 21
print(json.dumps({"f": value(lens.paraxial.f2()), "bf": -value(y[-2]) / value(u[-2])}))

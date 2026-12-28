"""US8416512B2/example-3: camera lens, 14 elements, 24.68 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 24.68 / 1.43

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    4: (-0.5899, 2.49784e-06, -2.9453434e-08, 2.5768918e-10, -1.4009078e-12, 4.3225532e-15, -7.2151872e-18, 4.9023334e-21),
    21: (1.4546, 1.8775703e-05, 8.1063935e-09, 5.2993933e-11, -2.7772358e-13, -1.7561293e-16, 2.955239e-18, -4.8207586e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.969, 2.07, (1.8061, 33.27)),  # 1
    (23.964, 5.22, None),
    (31.781, 2.5, (1.7725, 49.36)),
    (21.18, 17.448, None),
    (-37.75, 4.66, (1.60311, 60.69)),  # 5
    (-41.635, 3.0, None),
    (50.868, 7.1, (1.80518, 25.46)),
    (-534.811, 4.971, None),
    (-1096.936, 1.6, (1.497, 81.61)),
    (45.581, 3.985, None),  # 10
    (35.542, 7.985, (1.72916, 54.67)),
    (-74.565, 0.15, None),
    (-358.953, 5.0, (1.60625, 63.71)),
    (-32.99, 0.01, (1.514, 42.83)),
    (-32.99, 1.1, (1.6727, 32.17)),  # 15
    (69.897, 4.126, None),
    (INF, 6.229, None),  # 17: stop
    (-22.523, 1.2, (1.71736, 29.5)),
    (46.362, 0.01, (1.514, 42.83)),
    (46.362, 5.093, (1.7725, 49.36)),  # 20
    (-54.645, 1.088, None),
    (214.22, 6.496, (1.59319, 67.9)),
    (-30.894, 0.15, None),
    (-49.484, 3.845, (1.6968, 55.46)),
    (-30.653, 37.86, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8416512B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

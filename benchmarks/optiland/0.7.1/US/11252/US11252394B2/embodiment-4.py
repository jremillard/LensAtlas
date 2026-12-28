"""US11252394B2/embodiment-4: wide-angle lens, 9 elements, 1.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.8 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.246, 1.75, (1.95375, 32.3)),  # 1
    (8.333, 9.26, None),
    (-934.503, 0.95, (1.95375, 32.3)),
    (11.819, 5.54, None),
    (-18.679, 1.0, (1.88067, 41.1)),  # 5
    (13.556, 0.65, None),
    (18.4, 1.85, (1.89286, 20.4)),
    (-28.681, 17.0, None),
    (INF, 8.0, None),
    (INF, 2.18, None),  # 10: stop
    (20.0, 1.92, (1.51633, 64.1)),
    (-74.59, 6.0, None),
    (INF, 6.0, None),
    (36.227, 1.57, (1.43875, 94.9)),
    (-32.397, 1.43, None),  # 15
    (541.636, 2.57, (1.43875, 94.9)),
    (-8.431, 0.5, None),
    (-12.76, 1.2, (1.95375, 32.3)),
    (79.88, 0.5, None),
    (11.804, 2.53, (1.43875, 94.9)),  # 20
    (-19.379, 13.12, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 6.44677e-05, -5.47254e-06, 2.43046e-07, -6.92399e-09, 7.73097e-11),
    14: (0.0, -3.11886e-04, -3.26508e-06, -1.1252e-07, 0.0, 0.0),
    21: (0.0, 1.15426e-07, 1.95918e-08, 6.6305e-10, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11252394B2/embodiment-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

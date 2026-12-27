"""US11874527B2/example-6: camera lens, 13 elements, 36.54 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 36.54 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.741, 3.92, (1.7725, 49.6)),  # 1
    (-851.47, 0.15, None),
    (28.94, 6.73, (1.83481, 42.7)),
    (53.453, 1.56, None),
    (81.904, 3.28, (1.72047, 34.7)),  # 5
    (18.258, 7.54, None),
    (INF, 5.08, None),  # 7: stop
    (-27.317, 1.39, (1.738, 32.3)),
    (29.595, 8.79, (1.881, 40.1)),
    (-31.996, 2.12, None),  # 10
    (-21.263, 2.52, (1.72047, 34.7)),
    (-82.521, 0.15, None),
    (723.827, 7.1, (1.59522, 67.7)),
    (-28.93, 0.15, None),
    (625.332, 4.12, (1.7725, 49.5)),  # 15
    (-56.842, 2.64, None),
    (57.454, 3.46, (1.90525, 35)),
    (801.829, 2.62, None),
    (-80.235, 1.0, (1.5927, 35.3)),
    (25.297, 6.78, (2.0509, 26.9)),  # 20
    (130.809, 1.0, (1.92286, 18.9)),
    (26.17, 3.64, None),
    (84.911, 4.86, (1.72916, 54.7)),
    (-54.246, 7.0, None),
    (INF, 2.5, (1.51633, 64.1)),  # 25
    (INF, 2.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -2.77448e-06, -3.60131e-10, -1.23803e-11, 4.76619e-14, -6.88926e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11874527B2/example-6")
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

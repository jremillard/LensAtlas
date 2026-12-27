"""US11314066B2/example-4: wide-angle lens, 17 elements, 22.7 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 22.7 / 2.92
HALF_FIELD = 45.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (1059.3029, 1.0, (1.84666, 23.8)),  # 1
    (88.2318, 6.929, (1.90265, 35.72)),
    (403.3118, 0.2, None),
    (87.3429, 6.677, (1.816, 46.59)),
    (899.1448, 2.0, None),  # 5
    (145.1405, 1.0, (1.816, 46.59)),
    (21.3498, 7.013, None),
    (-93.6905, 1.0, (1.7725, 49.62)),
    (52.8889, 0.2, None),
    (40.8152, 5.067, (1.80518, 25.45)),  # 10
    (-74.961, 1.472, None),
    (-36.2791, 1.0, (1.804, 46.6)),
    (404.7262, 2.056, (2.00069, 25.46)),
    (-319.9567, 29.544, None),
    (INF, 0.2, None),  # 15: stop
    (88.2548, 3.685, (1.804, 46.6)),
    (-54.7142, 1.284, None),
    (-30.7175, 1.0, (1.68893, 31.16)),
    (-74.0526, 0.2, None),
    (56.5407, 4.903, (1.71999, 50.27)),  # 20
    (-44.361, 4.918, None),
    (-36.9664, 1.0, (1.72342, 38.03)),
    (80.5817, 6.941, None),
    (573.8232, 6.525, (1.59349, 67)),
    (-22.0116, 1.0, (1.71736, 29.57)),  # 25
    (-42.4849, 12.867, None),
    (50.537, 6.205, (1.55332, 71.68)),
    (-153.3313, 7.757, None),
    (-95.1749, 3.228, (1.59551, 39.21)),
    (84.3183, 7.544, None),  # 30
    (40.566, 7.785, (1.59551, 39.21)),
    (180.717, 13.254842, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.07708e-06, -2.41884e-09, 5.80958e-12, -5.587e-15),
    28: (0.0, 2.10709e-06, 4.40633e-09, -1.52762e-11, 2.31569e-14),
    29: (0.0, -6.15448e-06, 7.32819e-09, -2.45254e-11, 3.72863e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314066B2/example-4")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

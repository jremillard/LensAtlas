"""US12326546B2/example-3: wide-angle lens, 15 elements, 19.175 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 19.175 / 1.88
HALF_FIELD = 48.445

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.5762, 5.5887, (1.58144, 40.9)),  # 1
    (91.8932, 2.4026, None),
    (46.1343, 1.0, (1.90366, 31.3)),
    (14.1042, 6.1725, None),
    (31.8966, 1.0, (1.59282, 68.6)),  # 5
    (17.2625, 4.2981, None),
    (101.3949, 1.0, (1.437, 95.1)),
    (31.1098, 3.3094, None),
    (527.3998, 7.0133, (2.001, 29.1)),
    (-34.5941, 2.8105, None),  # 10
    (-11.2032, 2.2154, (1.58699, 59.5)),
    (-16.0138, 4.5811, None),
    (INF, 2.6, None),  # 13: stop
    (50.3914, 6.1981, (1.59282, 68.6)),
    (-34.7047, 0.5, None),  # 15
    (137.4474, 2.07, (1.64769, 33.8)),
    (6883.03, 0.5, None),
    (69.5589, 1.0, (1.91082, 35.2)),
    (15.1655, 0.01, (1.56732, 42.8)),
    (15.1655, 7.776, (1.55032, 75.5)),  # 20
    (-89.3985, 2.1371, None),
    (236.8208, 5.2027, (1.58699, 59.5)),
    (-32.7172, 1.8736, None),
    (-37.5456, 3.0399, (1.58699, 59.5)),
    (461.5252, 7.0167, None),  # 25
    (68.7517, 8.1187, (1.59349, 67)),
    (-28.8313, 0.3711, None),
    (-56.1936, 1.3944, (1.84666, 23.8)),
    (120.6854, 18.786627, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.879475, 2.49983e-04, -9.14352e-07, 2.48418e-09, 0.0),
    12: (0.11016, 2.4166e-04, -5.00473e-07, 7.68041e-10, 4.63103e-12),
    22: (0.0, 1.93299e-05, -1.37964e-07, 4.59455e-10, 3.25229e-13),
    23: (0.0, 2.70521e-05, -2.54348e-07, 1.17625e-09, -2.40687e-12),
    24: (0.267092, 1.51171e-04, -6.95355e-07, 2.31329e-09, -4.60797e-12),
    25: (1.0, 1.52464e-04, -3.66743e-07, 3.63255e-10, -6.45997e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12326546B2/example-3")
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

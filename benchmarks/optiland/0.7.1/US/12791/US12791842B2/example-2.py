"""US12791842B2/example-2: camera lens, 10 elements, 28.824 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 28.824 / 2.91
HALF_FIELD = 38.029

ROWS = [  # radius, thickness, (index, Abbe number)
    (-67.65263, 0.8, (1.53172, 48.78)),  # 1
    (18.07229, 1.03, None),
    (19.61204, 2.3, (1.804, 46.6)),
    (INF, 1.0, None),
    (INF, 4.85, None),  # 5: stop
    (39.03942, 3.0, (2.001, 29.12)),
    (-14.018, 0.7, (1.80518, 25.45)),
    (44.52125, 3.457, None),
    (-11.08066, 0.9, (1.80809, 22.74)),
    (-29.93301, 0.15, None),  # 10
    (INF, 6.55, (1.804, 46.6)),
    (-17.50329, 0.14, (1.56093, 36.64)),
    (-16.27553, 4.45, None),
    (-26.85154, 2.0, (1.53113, 55.73)),
    (-28.96313, 0.2, None),  # 15
    (INF, 4.5, (1.804, 46.6)),
    (-36.85132, 3.7, None),
    (-34.46648, 1.2, (1.64769, 33.73)),
    (173.14403, 11.223, None),
    (INF, 1.6, (1.5168, 63.88)),  # 20
    (INF, 0.859671, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    13: (0.0, 2.85655e-05, -1.38279e-08, 5.79289e-10, 9.06875e-13, -2.2576e-15, 1.3307e-17),
    14: (0.0, 2.41081e-05, 9.24872e-08, -6.64821e-10, 1.30136e-12, 8.8976e-16, 0.0),
    15: (0.0, 3.97489e-05, 2.41498e-07, -1.14609e-09, 2.49848e-12, -2.3864e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791842B2/example-2")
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

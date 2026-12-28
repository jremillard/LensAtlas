"""US9007703B2/example-5: camera lens, 9 elements, 40 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 40 / 2.87
HALF_FIELD = 20.504

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.0832, 3.5, (1.882997, 40.76)),  # 1
    (289.4752, 1.5, (1.51633, 64.14)),
    (13.0001, 12.5, None),
    (39.0426, 6.1, (1.699998, 48.08)),
    (-14.3688, 1.5, (1.581439, 40.75)),  # 5
    (193.6469, 2.5, None),
    (INF, 8.0, None),  # 7: stop
    (-36.6799, 1.4, (1.755199, 27.51)),
    (46.3094, 1.7, None),
    (-75.9583, 3.3, (1.729157, 54.68)),  # 10
    (-28.3466, 0.24, None),
    (54.4214, 3.9, (1.729157, 54.68)),
    (-36.7891, 2.0, None),
    (-134.952, 1.6, (1.804, 46.57)),
    (44.8591, 1.0, None),  # 15
    (95.5721, 3.6, (1.72, 41.98)),
    (-56.128, 39.8, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.0, -4.37302e-09),
    13: (0.1778, 0.0, 0.0),
    15: (-0.2335, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9007703B2/example-5")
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

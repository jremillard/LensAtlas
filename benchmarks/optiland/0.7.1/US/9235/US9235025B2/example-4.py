"""US9235025B2/example-4: camera lens, 10 elements, 50.75 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 50.75 / 1.45
HALF_FIELD = 23.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.556, 5.51, (1.854, 40.4)),  # 1
    (-185.573, 1.55, None),
    (-82.615, 1.3, (1.80809, 22.8)),
    (116.619, 0.2, None),
    (95.909, 4.83, (1.883, 40.8)),  # 5
    (-85.738, 0.48, None),
    (673.485, 2.92, (1.80809, 22.8)),
    (-68.661, 1.6, (1.72916, 54.7)),
    (31.342, 11.19, None),
    (INF, 0.7, None),  # 10: stop
    (49.193, 4.72, (1.804, 46.6)),
    (-47.373, 1.2, (1.64769, 33.8)),
    (31.079, 7.72, None),
    (-16.912, 1.5, (1.85478, 24.8)),
    (170.183, 7.47, (1.883, 40.8)),  # 15
    (-25.506, 0.15, None),
    (138.154, 6.83, (1.854, 40.4)),
    (-42.713, 38.29, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.03324e-06, -1.40953e-09, 1.77105e-12, 8.86546e-18, 0.0),
    9: (0.0, 6.61881e-07, 1.24378e-08, -1.05623e-10, 4.7196e-13, -8.97003e-16),
    18: (0.0, 1.91816e-06, 1.18504e-09, -2.06851e-12, 1.92835e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235025B2/example-4")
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

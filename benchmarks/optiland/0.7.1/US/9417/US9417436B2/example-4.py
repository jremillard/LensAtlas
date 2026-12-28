"""US9417436B2/example-4: camera lens, 14 elements, 34.3 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 34.3 / 1.45
HALF_FIELD = 32.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (84.113, 3.67, (1.58313, 59.4)),  # 1
    (27.189, 12.0, None),
    (-142.418, 1.93, (1.48749, 70.2)),
    (56.221, 3.57, None),
    (306.637, 4.38, (1.91082, 35.3)),  # 5
    (-107.662, 4.63, None),
    (-42.576, 1.84, (1.58144, 40.8)),
    (153.188, 0.15, None),
    (68.596, 8.13, (1.883, 40.8)),
    (-78.813, 0.2, None),  # 10
    (116.533, 8.32, (1.497, 81.5)),
    (-39.443, 1.2, (1.738, 32.3)),
    (-99.315, 7.29, None),
    (43.208, 5.78, (1.91082, 35.3)),
    (1115.555, 1.24, None),  # 15
    (223.896, 4.01, (1.618, 63.3)),
    (-128.145, 1.56, (1.738, 32.3)),
    (29.822, 5.81, None),
    (INF, 6.96, None),  # 19: stop
    (-21.015, 4.04, (1.497, 81.5)),  # 20
    (-16.448, 1.5, (1.69895, 30.1)),
    (-54.637, 0.15, None),
    (98.619, 7.64, (1.59522, 67.7)),
    (-31.682, 0.15, None),
    (-105.584, 4.34, (1.854, 40.4)),  # 25
    (-39.728, 38.996558, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.57357e-06, -2.21246e-09, -5.09498e-12, 1.13515e-14, -1.8841e-17),
    25: (0.0, -7.47181e-06, -9.29399e-10, -6.94083e-12, 4.32235e-15, -3.97435e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417436B2/example-4")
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

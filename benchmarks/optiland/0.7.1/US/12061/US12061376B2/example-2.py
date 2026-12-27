"""US12061376B2/example-2: camera lens, 13 elements, 49.001 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16  # not given in the patent
EPD = 49.001 / 1.47
HALF_FIELD = 25.7988

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.8582, 8.1957, (1.92286, 20.9)),  # 1
    (3077.2623, 1.2536, None),
    (483.0655, 1.5, (1.5168, 64.2)),
    (27.3169, 16.8091, None),
    (-29.415, 4.15, (1.80755, 40.9)),  # 5
    (-43.0052, 5.3925, None),
    (-39.2172, 7.0, (1.72916, 54.7)),
    (-36.0952, 1.5493, None),
    (107.0787, 10.8573, (1.59282, 68.6)),
    (-56.5395, 0.3, None),  # 10
    (76.9583, 9.5866, (1.59282, 68.6)),
    (-66.3273, 1.51, (1.85478, 24.8)),
    (40.5446, 3.7382, None),
    (49.7785, 10.0352, (1.83481, 42.7)),
    (-76.52, 1.0, None),  # 15
    (INF, 1.5, None),  # 16: stop
    (65.488, 1.4, (1.8061, 33.3)),
    (28.3351, 19.9887, None),
    (203.7401, 5.0078, (1.94595, 18)),
    (-67.1629, 2.0, None),  # 20
    (-329.7041, 1.51, (1.56732, 42.8)),
    (49.7035, 8.9393, (1.55032, 75.5)),
    (-58.2461, 6.2568, None),
    (-29.1377, 2.0, (1.68822, 31.1)),
    (-215.5886, 13.42, None),  # 25
    (INF, 2.1, (1.5168, 64.2)),
    (INF, 1.01785, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.63582e-05, 4.90963e-09, -4.42369e-11, 5.16463e-14),
    6: (0.0, 1.77232e-05, 5.86926e-09, -3.44143e-11, 3.24554e-14),
    24: (0.0, 1.43195e-05, 1.87688e-08, -6.26576e-11, 8.75135e-14),
    25: (0.0, 1.8297e-06, 1.405e-08, -4.86998e-11, 5.83021e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12061376B2/example-2")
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

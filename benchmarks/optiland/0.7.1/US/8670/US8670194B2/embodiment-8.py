"""US8670194B2/embodiment-8: camera lens, 9 elements, 13.55 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 13.55 / 2.58
HALF_FIELD = 39.154

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.0, 0.7, (1.58332, 59.1)),  # 1
    (6.811, 3.7833, None),
    (121.5537, 0.45, (1.56732, 42.8)),
    (10.3987, 0.01, (1.56732, 42.8)),
    (10.3987, 1.8165, (1.83481, 42.7)),  # 5
    (-45.3778, 0.1596, None),
    (INF, 3.37, None),  # 7: stop
    (-21.9439, 1.382, (1.8042, 46.5)),
    (-11.9289, 2.5365, None),
    (INF, 1.4596, None),  # 10
    (-9.3683, 0.45, (1.84666, 23.8)),
    (54.7443, 0.01, (1.56732, 42.8)),
    (54.7443, 3.2928, (1.8042, 46.5)),
    (-9.9425, 0.2, None),
    (184.2954, 1.5099, (1.80359, 40.8)),  # 15
    (-34.1785, 16.568631, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.31e-05, 5.94e-06, -3.37e-07, 8.57e-09),
    16: (0.0, 4.59e-05, 8.54e-07, -1.91e-08, 1.88e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-8")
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

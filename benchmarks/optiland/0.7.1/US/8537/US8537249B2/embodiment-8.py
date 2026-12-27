"""US8537249B2/embodiment-8: camera lens, 13 elements, 15.45 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 15.45 / 3.61
HALF_FIELD = 38.1157

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.4275, 1.0, (1.84666, 23.8)),  # 1
    (19.9036, 5.4595, (1.772, 50)),
    (789.187, 1.1121, None),
    (-1212.7336, 0.85, (1.91082, 35.2)),
    (9.995, 3.7197, None),  # 5
    (-24.5849, 1.0, (1.694, 56.3)),
    (36.1331, 0.15, None),
    (21.1377, 1.9397, (1.94595, 18)),
    (155.3315, 14.8073, None),
    (10.007, 2.1554, (1.70154, 41.1)),  # 10
    (17.0094, 0.15, None),
    (9.5917, 0.5, (1.90366, 31.3)),
    (6.2116, 2.5722, (1.512, 52.1)),
    (13.3104, 2.2798, None),
    (INF, 3.5, None),  # 15: stop
    (16.6001, 3.1714, (1.5425, 62.9)),
    (-10.9398, 0.5, (1.78472, 25.7)),
    (-16.7914, 3.1, None),
    (19.9995, 0.6, (1.8061, 33.3)),
    (11.346, 4.6826, None),  # 20
    (-17.8052, 0.6, (1.8061, 33.3)),
    (-37.2607, 2.3035, None),
    (95.8808, 3.8966, (1.81, 41)),
    (-38.5483, 14.949486, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.69002e-06, 0.0),
    6: (0.0, 1.32707e-05, 1.78869e-07),
    14: (0.0, 1.86448e-04, 1.70072e-06),
    16: (0.0, -8.76199e-05, 3.00389e-07),
    24: (0.0, 2.15266e-06, -1.17156e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8537249B2/embodiment-8")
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

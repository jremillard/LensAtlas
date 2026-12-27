"""US8400719B2/example-5: camera lens, 9 elements, 16.707 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 16.707 / 1.76
HALF_FIELD = 33.5429

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.6444, 2.7704, (1.72916, 54.7)),  # 1
    (40.8874, 0.2, None),
    (19.5488, 1.0, (1.48749, 70.4)),
    (7.9918, 5.4548, None),
    (INF, 3.5359, None),  # 5: stop
    (-7.703, 0.7, (1.61841, 35.6)),
    (16.9698, 0.01, (1.56732, 42.8)),
    (16.9698, 3.7583, (1.883, 40.8)),
    (-14.8997, 0.2, None),
    (41.5813, 3.4616, (1.883, 40.8)),  # 10
    (-14.0175, 0.01, (1.56732, 42.8)),
    (-14.0175, 0.7, (1.78186, 25.7)),
    (37.4426, 0.2, None),
    (41.6986, 2.5, (1.79656, 46.9)),
    (-26.1476, 16.496013, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 9.48672e-06, -1.25461e-07, 5.5488e-10),
    14: (0.0, 5.69581e-05, 4.22989e-07, 1.28103e-08),
    15: (-1.64452, 1.26186e-04, 4.12313e-07, 2.08508e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-5")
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

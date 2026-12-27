"""US8934176B2/example-2: camera lens, 11 elements, 10.3 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.3 / 3.51
HALF_FIELD = 39.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.2784, 1.3, (1.85135, 40.1)),  # 1
    (8.9447, 5.3, None),
    (-301.3986, 1.0, (1.883, 40.76)),
    (12.6615, 1.06, None),
    (18.9306, 1.56, (1.76346, 26.38)),  # 5
    (27.0707, 1.36, None),
    (18.2904, 2.18, (1.86074, 23.06)),
    (58.5517, 21.1546, None),
    (16.7318, 1.39, (1.85135, 40.1)),
    (11.1081, 1.81, (1.5809, 57.73)),  # 10
    (676.4968, 4.0108, None),
    (INF, 1.0, None),  # 12: stop
    (134.3575, 1.83, (1.75197, 47.49)),
    (-10.035, 1.0, (1.83781, 31.56)),
    (-34.0385, 1.8, None),  # 15
    (13.9946, 1.35, (1.77377, 47.17)),
    (24.7571, 2.13, None),
    (-54.0166, 0.8, (1.8937, 35.17)),
    (9.5527, 1.8, (1.73077, 40.5)),
    (-53.9739, 20.738833, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8399, 9.134e-05, 4.5205e-07, 5.5818e-09, -2.4977e-11),
    9: (-4.5386, 1.0402e-04, -8.0989e-07, 1.5095e-08, -1.1446e-10),
    16: (-1.0568, 1.5624e-04, 1.5318e-06, 1.2547e-08, 0.0),
    20: (0.0, 1.9868e-04, 1.8409e-06, 9.4693e-08, -1.4396e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8934176B2/example-2")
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

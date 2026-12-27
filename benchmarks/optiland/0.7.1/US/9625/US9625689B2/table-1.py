"""US9625689B2/table-1: camera lens, 15 elements, 28.5 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 28.5 / 1.45
HALF_FIELD = 37.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (84.252, 2.4, (1.741, 52.67)),  # 1
    (30.284, 6.24, None),
    (57.477, 2.1, (1.7725, 49.6)),
    (36.791, 0.2, (1.55389, 38.09)),
    (32.506, 12.47, None),  # 5
    (498.367, 6.33, (1.744, 44.79)),
    (-54.7, 1.3, (1.52699, 53)),
    (320.562, 0.2, None),
    (84.738, 5.36, (1.74806, 50)),
    (-139.358, 5.0, None),  # 10
    (-75.418, 1.3, (1.48749, 70.4)),
    (53.719, 2.98, (1.834, 37.16)),
    (118.654, 7.55, None),
    (45.171, 3.76, (1.6968, 55.52)),
    (121.944, 0.2, None),  # 15
    (39.937, 6.09, (1.6968, 55.52)),
    (-136.788, 0.2, None),
    (138.447, 1.3, (1.62004, 36.3)),
    (27.404, 5.0, None),
    (INF, 6.67, None),  # 20: stop
    (-22.64, 1.3, (1.78472, 25.68)),
    (65.85, 5.67, (1.7725, 49.6)),
    (-59.294, 1.14, None),
    (256.664, 6.0, (1.741, 52.67)),
    (-37.599, 0.2, None),  # 25
    (-56.322, 4.25, (1.7725, 49.61)),
    (-31.87, 38.106066, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.9571, -6.54648e-08, -1.07103e-09, -2.03329e-12),
    23: (-20.4965, 2.12065e-06, 3.80233e-08, -5.28645e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625689B2/table-1")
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

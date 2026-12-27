"""US9625689B2/example-2: camera lens, 15 elements, 27.99 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 27.99 / 1.45
HALF_FIELD = 38.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.583, 2.4, (1.741, 52.67)),  # 1
    (30.054, 6.93, None),
    (68.341, 2.1, (1.7725, 49.6)),
    (36.441, 0.2, (1.55389, 38.09)),
    (33.585, 12.5, None),  # 5
    (-176.482, 3.98, (1.744, 44.79)),
    (-61.111, 1.3, (1.52599, 53.31)),
    (-288.957, 0.2, None),
    (150.265, 5.5, (1.74806, 50)),
    (-78.414, 5.0, None),  # 10
    (-63.966, 1.3, (1.48749, 70.4)),
    (68.577, 2.82, (1.834, 37.16)),
    (186.927, 7.81, None),
    (39.297, 4.23, (1.6968, 55.52)),
    (103.599, 0.2, None),  # 15
    (39.021, 6.42, (1.6968, 55.52)),
    (-148.831, 0.2, None),
    (113.771, 1.3, (1.61266, 44.46)),
    (26.212, 5.0, None),
    (INF, 7.01, None),  # 20: stop
    (-22.122, 1.3, (1.78472, 25.68)),
    (49.85, 5.35, (1.7725, 49.6)),
    (-53.784, 1.79, None),
    (407.632, 6.0, (1.755, 52.31)),
    (-36.823, 0.2, None),  # 25
    (-51.964, 4.18, (1.7725, 49.61)),
    (-31.344, 38.118181, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.984, 8.67227e-07, -2.6224e-10, -1.5884e-12),
    23: (-20.8758, -9.08714e-07, 5.51987e-08, -7.9705e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625689B2/example-2")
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

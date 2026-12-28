"""US11378787B2/example-1: camera lens, 11 elements, 36 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 36 / 1.85
HALF_FIELD = 31.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-101.398, 1.2, (1.8081, 22.8)),  # 1
    (27.457, 1.96, None),
    (43.072, 4.35, (2.001, 29.1)),
    (-76.107, 4.94, None),
    (-43.452, 1.34, (1.51742, 52.4)),  # 5
    (20.892, 6.97, (1.834, 37.2)),
    (-57.86, 2.0, None),
    (INF, 9.0, None),  # 8: stop
    (-46.158, 2.0, (1.58313, 59.4)),
    (-22.244, 0.49, None),  # 10
    (-25.258, 4.23, (1.834, 37.2)),
    (-10.915, 1.0, (1.80518, 25.4)),
    (219.604, 5.99, None),
    (394.851, 3.23, (1.58913, 61.1)),
    (-59.412, 0.5, None),  # 15
    (-138.542, 5.23, (1.801, 35)),
    (-32.649, 0.5, None),
    (191.652, 3.64, (1.6968, 55.5)),
    (-77.278, 8.75, None),
    (-34.676, 1.0, (1.58144, 40.8)),  # 20
    (99.122, 11.65, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.86457e-05, -8.07285e-08, -1.41532e-10, -1.98576e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11378787B2/example-1")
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

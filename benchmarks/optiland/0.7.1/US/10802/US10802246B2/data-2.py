"""US10802246B2/data-2: camera lens, 11 elements, 34.528 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 34.528 / 1.85
HALF_FIELD = 32.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (-900.253, 1.0, (1.8081, 22.8)),  # 1
    (32.961, 2.61, None),
    (128.53, 2.84, (2.00069, 25.5)),
    (-85.228, 6.2, None),
    (-55.357, 1.3, (1.51742, 52.4)),  # 5
    (18.269, 5.79, (1.90043, 37.4)),
    (-463.005, 4.28, None),
    (INF, 3.03, None),  # 8: stop
    (59.088, 2.09, (1.6968, 55.5)),
    (-900.142, 3.73, None),  # 10
    (-37.39, 1.3, (1.58313, 59.4)),
    (-57.954, 0.47, None),
    (-99.383, 5.42, (1.883, 40.8)),
    (-12.804, 1.0, (1.85478, 24.8)),
    (76.703, 6.93, None),  # 15
    (485.755, 7.4, (1.90043, 37.4)),
    (-30.773, 0.95, None),
    (-456.823, 3.38, (1.7725, 49.6)),
    (-63.996, 9.76, None),
    (-31.886, 1.7, (1.64769, 33.8)),  # 20
    (-352.044, 12.005101, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.0593e-05, -8.25628e-08, -1.52011e-10, -1.03595e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10802246B2/data-2")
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

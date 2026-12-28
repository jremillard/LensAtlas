"""US9201219B2/table-33: camera lens, 10 elements, 90.2 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 90.2 / 2.85
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (752.09, 2.5, (1.744, 44.9)),  # 1
    (43.606, 12.88, None),
    (58.619, 7.49, (1.8061, 33.3)),
    (859.851, 8.85, None),
    (68.831, 7.08, (1.497, 81.6)),  # 5
    (-126.284, 9.62, None),
    (-254.859, 2.0, (1.63854, 55.5)),
    (115.686, 5.51, None),
    (INF, 7.23, None),  # 9: stop
    (-36.167, 1.4, (1.76182, 26.6)),  # 10
    (143.88, 8.0, (1.497, 81.6)),
    (-35.608, 0.25, None),
    (63.687, 7.0, (1.8061, 40.7)),
    (-124.847, 5.68, None),
    (-887.272, 1.5, (1.59551, 39.2)),  # 15
    (50.795, 6.57, None),
    (245.346, 5.34, (1.8061, 33.3)),
    (-60.009, 4.33, None),
    (-52.174, 1.45, (1.51742, 52.2)),
    (207.658, 68.703986, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.516e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-33")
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

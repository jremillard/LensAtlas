"""US8937773B2/example-4: wide-angle lens, 11 elements, 1 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 1 / 2.43
HALF_FIELD = 62.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.0683, 0.7074, (1.491, 57.58)),  # 1
    (3.5564, 3.479, None),
    (9.2249, 0.3144, (1.8061, 33.27)),
    (2.845, 1.2196, None),
    (4.1481, 0.3146, (1.6779, 55.34)),  # 5
    (2.3362, 1.5973, None),
    (-4.6452, 1.4758, (1.62041, 60.29)),
    (5.33, 0.1806, None),
    (7.3824, 1.0522, (1.62588, 35.7)),
    (-6.8256, 0.0315, None),  # 10
    (3.4847, 1.5721, (1.54072, 47.23)),
    (-14.0652, 1.9941, None),
    (-4.5157, 0.1888, (1.804, 46.58)),
    (7.3753, 0.0316, None),  # 14: stop
    (3.6443, 0.9434, (1.58313, 59.46)),  # 15
    (-3.6841, 0.1487, None),
    (5.4066, 0.7281, (1.48749, 70.23)),
    (-2.2312, 0.0158, None),
    (-5.4726, 0.1886, (1.90366, 31.32)),
    (2.8401, 0.0314, None),  # 20
    (3.0591, 0.8872, (1.497, 81.54)),
    (-2.7336, 2.9869, None),
    (INF, 0.1651, (1.51633, 64.14)),
    (INF, 0.1572, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-6.3152503, 1.19303e-02, -1.9946283e-03, -1.4350875e-05, 4.256179e-05, -1.565318e-06, -2.4953421e-07, 5.542318e-10, 2.5320293e-09),
    2: (-1.00000418198, 1.8996373e-02, -2.9852069e-03, -1.69009e-04, -4.1570218e-05, 3.8920747e-06, 5.2712891e-07, 1.1725887e-07, -1.6005831e-08),
    15: (0.0, 0.0, -2.038044e-02, 0.0, -2.8532257e-03, 0.0, -1.4086324e-04, 0.0, -2.9931843e-03),
    16: (0.0, 0.0, 1.9938452e-02, 0.0, 5.4627405e-03, 0.0, -6.0925453e-03, 0.0, 2.3244323e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8937773B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

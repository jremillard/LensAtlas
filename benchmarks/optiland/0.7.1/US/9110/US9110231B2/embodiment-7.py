"""US9110231B2/embodiment-7: camera lens, 9 elements, 1 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 2.09
HALF_FIELD = 42.8216

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.26, 0.0601, (1.88202, 37.2)),  # 1
    (0.5911, 0.3949, None),
    (-44.4379, 0.0515, (1.48749, 70.4)),
    (1.4183, 0.2205, None),
    (1.3804, 0.1392, (2.001, 29.1)),  # 5
    (-4.5139, 0.0682, None),
    (-1.5268, 0.0515, (1.80518, 25.5)),
    (-8.1945, 0.1462, (1.60311, 60.7)),
    (-1.084, 0.1887, None),
    (INF, 0.3046, None),  # 10: stop
    (-1.305, 0.0473, (1.82115, 24.1)),
    (9.8648, 0.0829, None),
    (-2.2619, 0.1378, (1.6968, 55.5)),
    (-0.8206, 0.0043, None),
    (-6.5333, 0.2913, (1.6968, 55.5)),  # 15
    (-0.7599, 0.0787, None),
    (-5.8548, 0.0515, (2.00069, 25.5)),
    (5.1312, 1.417401, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -6.96803e-02, 1.06733e-01, -2.79321e+00, 1.09438e+01, -2.32036e+01),
    11: (0.0, -1.19748e+00, 6.56409e-01, -3.20657e+01, 1.69965e+02, -5.87842e+02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-7")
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

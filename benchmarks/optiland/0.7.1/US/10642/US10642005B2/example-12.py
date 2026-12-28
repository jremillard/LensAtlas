"""US10642005B2/example-12: wide-angle lens, 4 elements, 1 mm, f/3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.43
STOP = 7
EPD = 1 / 3.7
HALF_FIELD = 82.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.63, 0.35, (1.5311, 56)),  # 1
    (1.461, 0.97, None),
    (-4.199, 0.35, (1.5311, 56)),
    (2.874, 0.27, None),
    (1.429, 0.68, (1.585, 30)),  # 5
    (-1.053, 0.03, None),
    (INF, 0.06, None),  # 7: stop
    (INF, 0.52, None),
    (2.493, 0.77, (1.5311, 56)),
    (5.195, 0.64, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.11948e-02, -2.52078e-04, -1.35304e-03),
    4: (0.0, 7.3769e-02, 4.51549e-01, 6.87041e-02),
    5: (0.0, -4.2439e-01, 0.0, 0.0),
    6: (0.0, -5.37916e-02, -2.29133e-02, 7.82891e-04),
    9: (0.0, -2.31127e-01, -6.23266e-02, -5.2798e-02),
    10: (0.0, 7.24503e-02, -2.88971e-01, 6.82544e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US10642005B2/example-12")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(build(0.0))
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))

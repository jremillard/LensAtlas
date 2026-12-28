"""US10642005B2/example-5: wide-angle lens, 4 elements, 1 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.36
STOP = 7
EPD = 1 / 4.5
HALF_FIELD = 87.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.266, 0.35, (1.5311, 56)),  # 1
    (1.302, 0.89, None),
    (-5.85, 0.35, (1.5311, 56)),
    (0.835, 0.24, None),
    (0.733, 0.81, (1.585, 30)),  # 5
    (-1.5, 0.03, None),
    (INF, 0.06, None),  # 7: stop
    (INF, 0.61, None),
    (2.209, 0.95, (1.5311, 56)),
    (-15.578, 0.68, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -5.91753e-02, -3.2938e-02, 1.08336e-03),
    4: (0.0, -2.56359e-01, -1.89685e-01, -9.64225e-02),
    5: (-1.751, 2.94042e-02, -1.17809e-02, 3.0068e-02),
    6: (0.0, 1.33106e-01, -5.35349e-02, 5.2175e-03),
    9: (0.0, -2.09685e-01, 3.58779e-02, -2.39322e-03),
    10: (0.0, -3.14701e-02, -1.06856e-01, -2.11857e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US10642005B2/example-5")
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

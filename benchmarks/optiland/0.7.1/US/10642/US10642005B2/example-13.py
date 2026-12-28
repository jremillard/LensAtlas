"""US10642005B2/example-13: wide-angle lens, 4 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.35
STOP = 7
EPD = 1 / 3.5
HALF_FIELD = 82.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.105, 0.34, (1.5311, 56)),  # 1
    (1.743, 1.01, None),
    (-8.456, 0.34, (1.5311, 56)),
    (1.051, 0.32, None),
    (1.349, 0.99, (1.585, 30)),  # 5
    (-1.214, 0.06, None),
    (INF, 0.06, None),  # 7: stop
    (INF, 0.7, None),
    (1.909, 0.63, (1.5311, 56)),
    (-16.821, 1.02, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, -3.60965e-02, 8.42392e-03),
    3: (0.0, 9.08146e-02, -9.01046e-02),
    4: (0.0, 2.45973e-01, 1.06391e-02),
    5: (0.0, -2.20568e-01, -7.39078e-02),
    6: (0.0, -2.26284e-02, 0.0),
    9: (0.0, -2.00902e-01, -6.10429e-02),
    10: (0.0, -8.19537e-03, -1.96347e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US10642005B2/example-13")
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

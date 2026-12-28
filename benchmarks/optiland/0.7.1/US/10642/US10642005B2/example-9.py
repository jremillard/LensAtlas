"""US10642005B2/example-9: wide-angle lens, 4 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.05
STOP = 7
EPD = 1 / 2.8
HALF_FIELD = 82.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (113.344, 0.34, (1.5311, 56)),  # 1
    (1.334, 0.98, None),
    (-3.496, 0.34, (1.5311, 56)),
    (3.599, 0.19, None),
    (1.13, 0.73, (1.585, 30)),  # 5
    (-1.55, 0.03, None),
    (INF, 0.06, None),  # 7: stop
    (INF, 0.46, None),
    (2.04, 0.95, (1.5311, 56)),
    (219.95, 0.73, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-23.102, 0.0, 0.0, 0.0),
    4: (30.0, -1.5692e-01, 2.67286e-01, 0.0),
    5: (0.0, -4.22868e-01, 0.0, 0.0),
    6: (0.0, -1.3033e-01, 3.96216e-02, 0.0),
    9: (0.0, -2.64274e-01, -3.90853e-01, 0.0),
    10: (0.0, 1.4696e-01, -3.92625e-01, 6.59913e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US10642005B2/example-9")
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

"""US10642005B2/example-14: wide-angle lens, 4 elements, 1 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.52
STOP = 7
EPD = 1 / 4.5
HALF_FIELD = 82.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.115, 0.35, (1.5311, 56)),  # 1
    (1.284, 0.83, None),
    (-6.99, 0.35, (1.5311, 56)),
    (0.761, 0.13, None),
    (0.796, 0.58, (1.585, 30)),  # 5
    (-1.084, 0.03, None),
    (INF, 0.06, None),  # 7: stop
    (INF, 0.69, None),
    (1.6, 0.67, (1.5311, 56)),
    (26.283, 0.76, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.43376e-01, -5.80962e-02, -1.71168e-04),
    4: (0.0, 2.81041e-01, -2.49472e-02, 6.07988e-03),
    5: (0.0, -1.74806e-01, -2.07877e-02, -3.00909e-03),
    6: (0.0, 1.41013e-01, 4.86899e-03, -2.48119e-03),
    9: (0.0, -2.32522e-01, 2.90456e-03, -8.06557e-05),
    10: (0.0, -4.34499e-03, -1.62862e-01, 2.32962e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US10642005B2/example-14")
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

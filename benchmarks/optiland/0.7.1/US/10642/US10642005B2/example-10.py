"""US10642005B2/example-10: wide-angle lens, 4 elements, 1 mm, f/3.7. Optiland 0.7.1.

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
EPD = 1 / 3.7
HALF_FIELD = 82.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (115.812, 0.35, (1.5311, 56)),  # 1
    (1.324, 1.04, None),
    (-2.011, 0.35, (1.5311, 56)),
    (-16.01, 0.22, None),
    (1.095, 0.69, (1.585, 30)),  # 5
    (-2.184, 0.03, None),
    (INF, 0.06, None),  # 7: stop
    (INF, 0.42, None),
    (2.085, 0.97, (1.5311, 56)),
    (-50.646, 0.74, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -1.30262e-02, -5.67154e-03, -8.46271e-04),
    3: (-11.257, 3.98509e-03, -7.08884e-03, -4.49387e-02),
    4: (0.0, 5.33704e-02, 6.02235e-02, 2.67858e-02),
    5: (0.0, -3.42506e-01, -8.29827e-02, -2.8705e-02),
    6: (0.0, -1.75043e-01, -2.00184e-02, -4.57555e-05),
    9: (0.0, -4.12047e-01, -1.54248e-01, -4.95521e-02),
    10: (0.0, 9.85228e-02, -3.21853e-01, 2.57604e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US10642005B2/example-10")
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

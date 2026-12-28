"""US8098441B2/embodiment-16: wide-angle lens, 5 elements, 1 mm, f/4.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 8.0
STOP = 4
EPD = 1 / 4.91
HALF_FIELD = 65.11309

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (6.8112, 0.4541, (1.88815, 40.76)),  # 1
    (0.6541, 0.4208, None),
    (4.9128, 0.6063, (1.93429, 18.9)),
    (INF, 0.0257, None),  # 4: stop
    (INF, 1.4911, (1.81078, 40.88)),  # 5
    (-1.3125, 0.0568, None),
    (5.2503, 1.0444, (1.73234, 54.68)),
    (-1.1352, 0.3266, (1.85504, 23.78)),
    (-7.233, 0.83, None),
    (INF, 1.5491, (1.51825, 64.14)),  # 10
    (INF, 0.009819, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.6773e-02, 1.4371e-02, 1.1602e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8098441B2/embodiment-16")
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
            material=AbbeMaterialE(*glass) if glass else "air",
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build(0.0)) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))

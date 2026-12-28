"""US8947789B2/example-10: wide-angle lens, 6 elements, 1.226 mm, f/6.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 6
EPD = 1.226 / 6.64
HALF_FIELD = 67.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.4, (1.882998, 40.8)),  # 1
    (0.797, 0.3, None),
    (3.067, 1.1, (1.647689, 33.79)),
    (-1.2, 0.35, (1.834807, 42.71)),
    (INF, 0.0, None),  # 5
    (INF, 0.035, None),  # 6: stop
    (INF, 0.8, (1.713003, 53.9)),
    (-1.591, 0.183, None),
    (3.945, 1.15, (1.743198, 49.34)),
    (-1.156, 0.4, (1.92286, 18.9)),  # 10
    (-3.433, 0.428, None),
    (INF, 3.5, (1.559196, 53.9)),
    (INF, 0.3, (1.516329, 64.1)),
    (INF, 0.000498, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8947789B2/example-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build(0.0)) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))

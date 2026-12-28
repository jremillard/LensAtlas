"""US11307382B2/example-5: camera lens, 11 elements, 71.09 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 71.09 / 1.86
HALF_FIELD = 16.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.307, 4.81, (1.58718, 69)),  # 1
    (2917.36, 0.15, None),
    (37.731, 4.94, (1.69213, 58)),
    (95.607, 8.7, None),
    (-272.228, 1.2, (1.71526, 29.2)),  # 5
    (30.833, 9.29, None),
    (INF, 4.0, None),  # 7: stop
    (71.548, 3.52, (1.77456, 49.4)),
    (-93.145, 2.5, None),
    (-141.581, 2.85, (1.92286, 20.9)),  # 10
    (-35.153, 1.0, (1.72051, 36.1)),
    (35.617, 2.27, None),
    (34.846, 8.2, (1.88165, 37.7)),
    (-43.732, -0.03, None),
    (-45.039, 1.6, (1.74258, 27.9)),  # 15
    (18.0, 11.98, (1.66976, 32.3)),
    (89.462, 7.0, None),
    (-24.504, 1.6, (1.80803, 22.8)),
    (-47.02, 0.15, None),
    (133.582, 3.73, (1.98464, 28)),  # 20
    (-195.679, 13.028209, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307382B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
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

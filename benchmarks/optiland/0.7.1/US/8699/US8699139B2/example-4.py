"""US8699139B2/example-4: telephoto lens, 17 elements, 122.692 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 45000.0
STOP = 23
EPD = 122.692 / 2.5
HALF_FIELD = 9.255

ROWS = [  # radius, thickness, (index, Abbe number)
    (401.263, 9.097, (1.80611, 40.73)),  # 1
    (154.729, 5.126, None),
    (154.947, 24.748, (1.618, 63.39)),
    (-833.999, 6.801, None),
    (186.668, 12.0, (1.48749, 70.44)),  # 5
    (308.062, 112.625, None),
    (256.321, 3.24, (1.497, 81.6)),
    (59.936, 17.391, None),
    (-230.55, 4.091, (1.43875, 94.93)),
    (92.239, 2.549, None),  # 10
    (76.57, 6.003, (1.7859, 43.93)),
    (129.457, 12.734, None),
    (-70.533, 3.0, (1.62588, 35.74)),
    (692.645, 8.145, None),
    (6898.211, 6.396, (1.883, 40.8)),  # 15
    (-97.223, 5.321, None),
    (-83.981, 3.0, (1.56732, 42.84)),
    (303.707, 7.476, None),
    (-217.527, 4.925, (1.834, 37.34)),
    (-136.912, 2.5, None),  # 20
    (174.938, 5.813, (1.834, 37.34)),
    (-297.909, 2.405, None),
    (INF, 65.629, None),  # 23: stop
    (-105.262, 3.0, (1.7859, 43.93)),
    (144.951, 3.534, None),  # 25
    (306.172, 9.76, (1.43875, 94.93)),
    (-93.064, 0.1, None),
    (102.509, 12.666, (1.497, 81.6)),
    (-187.173, 13.923, None),
    (135.688, 4.5, (1.7859, 43.93)),  # 30
    (71.729, 3.817, None),
    (83.258, 10.0, (1.497, 81.6)),
    (-391.124, 23.979, None),
    (316.178, 10.0, (1.497, 81.6)),
    (-272.344, 23.737, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.0, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-4")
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
out["bf"] = paraxial_focus(build(0.0))
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))

"""US8699139B2/example-8: camera lens, 17 elements, 57.404 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 45000.0
STOP = 19
EPD = 57.404 / 2.5
HALF_FIELD = 19.207

ROWS = [  # radius, thickness, (index, Abbe number)
    (150.676, 13.16, (1.5168, 64.2)),  # 1
    (-9365.927, 0.5, None),
    (133.617, 4.675, (1.497, 81.61)),
    (61.897, 22.049, None),
    (-258.22, 3.723, (1.757, 47.73)),  # 5
    (104.445, 10.866, None),
    (-311.434, 4.977, (1.497, 81.61)),
    (169.469, 42.66, None),
    (-352.08, 5.806, (1.6727, 32.17)),
    (143.422, 2.454, None),  # 10
    (155.035, 14.512, (1.744, 44.9)),
    (-117.494, 68.887, None),
    (-88.784, 3.143, (1.51742, 52.16)),
    (227.781, 3.642, None),
    (665.23, 6.319, (1.497, 81.61)),  # 15
    (-130.16, 1.571, None),
    (222.799, 8.682, (1.497, 81.61)),
    (-116.901, 85.598, None),
    (INF, 3.724, None),  # 19: stop
    (-207.255, 2.657, (1.497, 81.61)),  # 20
    (78.275, 2.104, None),
    (79.598, 6.741, (1.8061, 40.73)),
    (-10349.824, 73.267, None),
    (-60.522, 2.292, (1.883, 40.8)),
    (188.255, 2.701, None),  # 25
    (277.921, 7.612, (1.497, 81.61)),
    (-86.568, 0.2, None),
    (175.504, 11.753, (1.497, 81.61)),
    (-75.308, 0.2, None),
    (323.871, 4.519, (1.8042, 46.49)),  # 30
    (75.015, 3.007, None),
    (84.921, 10.679, (1.497, 81.61)),
    (-260.719, 0.7, None),
    (111.717, 8.276, (1.497, 81.61)),
    (-423.445, 19.078, None),  # 35
    (INF, 116.5, (1.5168, 64.2)),
    (INF, 5.0, None),
    (INF, 3.0, (1.48749, 70.45)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-8")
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

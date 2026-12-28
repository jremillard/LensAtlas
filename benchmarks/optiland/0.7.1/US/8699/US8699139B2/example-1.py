"""US8699139B2/example-1: camera lens, 16 elements, 85.352 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 45000.0
STOP = 21
EPD = 85.352 / 2.5
HALF_FIELD = 13.183

ROWS = [  # radius, thickness, (index, Abbe number)
    (348.18, 6.796, (1.8061, 40.73)),  # 1
    (133.294, 35.757, None),
    (152.166, 25.303, (1.48749, 70.45)),
    (-313.986, 0.2, None),
    (149.844, 8.497, (1.58913, 61.24)),  # 5
    (295.633, 79.069, None),
    (213.514, 3.545, (1.497, 81.61)),
    (56.325, 15.041, None),
    (-314.856, 2.997, (1.497, 81.61)),
    (48.801, 2.691, None),  # 10
    (51.451, 6.514, (1.8042, 46.49)),
    (105.477, 8.867, None),
    (-78.716, 1.928, (1.6727, 32.17)),
    (147.007, 23.121, None),
    (520.229, 5.016, (1.883, 40.8)),  # 15
    (-134.425, 0.2, None),
    (385.532, 3.198, (1.883, 40.8)),
    (-471.963, 6.04, None),
    (92.46, 2.654, (1.6727, 32.17)),
    (105.093, 5.422, None),  # 20
    (INF, 59.776, None),  # 21: stop
    (-61.37, 4.278, (1.8042, 46.49)),
    (200.163, 2.795, None),
    (334.73, 8.908, (1.497, 81.61)),
    (-76.012, 0.2, None),  # 25
    (166.588, 10.823, (1.497, 81.61)),
    (-82.86, 0.215, None),
    (222.187, 5.336, (1.883, 40.8)),
    (78.922, 2.936, None),
    (89.154, 9.819, (1.497, 81.61)),  # 30
    (-304.102, 0.745, None),
    (105.484, 9.164, (1.497, 81.61)),
    (-517.689, 19.676, None),
    (INF, 116.5, (1.5168, 64.2)),
    (INF, 5.0, None),  # 35
    (INF, 3.0, (1.48749, 70.45)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-1")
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

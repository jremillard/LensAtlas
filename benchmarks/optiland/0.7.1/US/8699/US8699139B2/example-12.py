"""US8699139B2/example-12: camera lens, 17 elements, 57.444 mm, f/2.5. Optiland 0.7.1.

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
EPD = 57.444 / 2.5
HALF_FIELD = 19.194

ROWS = [  # radius, thickness, (index, Abbe number)
    (187.363, 10.5, (1.691, 54.69)),  # 1
    (1279.766, 0.3, None),
    (126.854, 5.2, (1.497, 81.6)),
    (70.611, 17.099, None),
    (1107.913, 4.3, (1.497, 81.6)),  # 5
    (83.366, 14.23, None),
    (-298.63, 3.8, (1.6727, 32.17)),
    (198.143, 20.127, None),
    (-258.316, 4.8, (1.5927, 35.44)),
    (149.477, 32.875, None),  # 10
    (489.465, 10.0, (1.7433, 49.22)),
    (-140.748, 38.524, None),
    (-82.749, 3.8, (1.6485, 53.03)),
    (217.607, 4.495, None),
    (2449.065, 8.5, (1.59282, 68.62)),  # 15
    (-114.83, 0.3, None),
    (174.93, 14.0, (1.497, 81.6)),
    (-105.016, 95.627, None),
    (-490.329, 3.0, (1.497, 81.6)),
    (77.468, 3.879, None),  # 20
    (81.645, 10.269, (1.702, 40.19)),
    (1660.162, 7.692, None),
    (INF, 77.19, None),  # 23: stop
    (-69.095, 3.5, (1.883, 40.76)),
    (247.45, 3.101, None),  # 25
    (319.118, 8.962, (1.497, 81.6)),
    (-85.363, 0.3, None),
    (180.166, 10.499, (1.497, 81.6)),
    (-99.06, 0.3, None),
    (165.607, 3.2, (1.883, 40.76)),  # 30
    (73.996, 3.126, None),
    (81.117, 9.59, (1.497, 81.6)),
    (-868.939, 0.7, None),
    (128.202, 8.021, (1.497, 81.6)),
    (-348.482, 18.735, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.5, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-12")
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

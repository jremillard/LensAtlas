"""US8699139B2/example-10: camera lens, 17 elements, 57.358 mm, f/2.5. Optiland 0.7.1.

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
EPD = 57.358 / 2.5
HALF_FIELD = 19.221

ROWS = [  # radius, thickness, (index, Abbe number)
    (191.085, 10.5, (1.691, 54.69)),  # 1
    (2115.024, 0.3, None),
    (165.921, 5.2, (1.497, 81.6)),
    (75.783, 14.271, None),
    (368.96, 4.3, (1.497, 81.6)),  # 5
    (77.859, 16.064, None),
    (-197.703, 3.8, (1.6727, 32.17)),
    (659.318, 20.008, None),
    (-180.154, 4.8, (1.5927, 35.44)),
    (136.161, 33.553, None),  # 10
    (511.352, 10.0, (1.7433, 49.22)),
    (-134.803, 33.968, None),
    (-83.38, 3.8, (1.6485, 53.03)),
    (218.058, 4.626, None),
    (4477.803, 8.5, (1.59282, 68.62)),  # 15
    (-114.444, 0.3, None),
    (172.742, 14.0, (1.497, 81.6)),
    (-105.505, 95.621, None),
    (-499.023, 3.0, (1.497, 81.6)),
    (76.826, 4.808, None),  # 20
    (81.545, 8.042, (1.702, 40.19)),
    (1626.794, 5.868, None),
    (INF, 79.443, None),  # 23: stop
    (-67.603, 3.5, (1.883, 40.76)),
    (271.928, 3.078, None),  # 25
    (365.371, 9.022, (1.497, 81.6)),
    (-82.183, 0.3, None),
    (182.702, 10.624, (1.497, 81.6)),
    (-98.167, 0.3, None),
    (177.255, 3.2, (1.883, 40.76)),  # 30
    (75.829, 3.101, None),
    (83.45, 9.748, (1.497, 81.6)),
    (-579.13, 0.7, None),
    (130.467, 7.855, (1.497, 81.6)),
    (-370.385, 18.59, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.5, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-10")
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

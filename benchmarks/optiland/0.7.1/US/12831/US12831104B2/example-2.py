"""US12831104B2/example-2: camera lens, 12 elements, 84.853 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 84.853 / 1.85
HALF_FIELD = 14.001

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.5903, 6.716, (1.8081, 22.76)),  # 1
    (250.0, 4.134, None),
    (54.4191, 3.242, (1.7725, 49.6)),
    (87.8376, 0.1, None),
    (42.6165, 6.392, (1.456, 91.37)),  # 5
    (-1029.0613, 1.2, (2.0007, 25.46)),
    (30.7264, 7.02, None),
    (33.1538, 7.106, (1.4978, 82.57)),
    (2847.8763, 2.046, None),
    (INF, 1.5, None),  # 10: stop
    (1361.3846, 1.2, (1.553, 55.07)),
    (35.8243, 11.802, None),
    (105.7816, 1.2, (1.8052, 25.46)),
    (30.0129, 5.549, (1.7292, 54.67)),
    (177.6261, 7.465, None),  # 15
    (70.0, 6.745, (2.0007, 25.46)),
    (-91.9564, 6.374, None),
    (135.9285, 1.2, (1.673, 38.26)),
    (50.2105, 7.839, None),
    (85.3901, 2.439, (2.001, 29.13)),  # 20
    (157.8735, 6.189, None),
    (-36.1082, 4.843, (1.8081, 22.76)),
    (-200.0, 9.15, None),
    (INF, 1.6, (1.5168, 63.88)),
    (INF, 0.999942, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12831104B2/example-2")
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

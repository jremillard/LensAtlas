"""US10746974B2/embodiment-5: telephoto lens, 16 elements, 588 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 588 / 4.12
HALF_FIELD = 2.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (222.557, 15.51, (1.437, 95.1)),  # 1
    (-3824.156, 175.33, None),
    (134.212, 14.56, (1.437, 95.1)),
    (-221.492, 1.6, (1.834, 37.34)),
    (227.294, 0.15, None),  # 5
    (89.69, 10.58, (1.437, 95.1)),
    (390.632, 45.04, None),
    (72.359, 4.31, (1.84666, 23.88)),
    (120.365, 0.15, None),
    (94.171, 2.0, (1.8042, 46.5)),  # 10
    (39.335, 9.66, (1.437, 95.1)),
    (224.353, 6.34, None),
    (INF, 3.46, None),  # 13: stop
    (424.882, 1.6, (1.59349, 67)),
    (61.828, 36.05, None),  # 15
    (235.251, 1.5, (1.89286, 20.36)),
    (45.626, 5.13, (1.738, 32.26)),
    (-271.653, 1.0, None),
    (76.505, 3.93, (1.80518, 25.46)),
    (-115.862, 1.3, (1.59349, 67)),  # 20
    (42.193, 4.09, None),
    (-98.62, 1.3, (1.816, 46.62)),
    (88.001, 3.82, None),
    (71.537, 2.98, (1.85478, 24.8)),
    (-1313.72, 45.91, None),  # 25
    (91.008, 9.19, (1.66565, 35.64)),
    (-79.552, 1.5, (1.89286, 20.36)),
    (286.749, 5.0, None),
    (INF, 2.2, (1.51633, 64.14)),
    (INF, 60.35, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10746974B2/embodiment-5")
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

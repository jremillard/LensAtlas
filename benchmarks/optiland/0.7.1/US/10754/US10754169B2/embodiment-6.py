"""US10754169B2/embodiment-6: telephoto lens, 13 elements, 133.33 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 133.33 / 2.06
HALF_FIELD = 9.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (141.813, 4.48, (1.48749, 70.2)),  # 1
    (491.458, 0.15, None),
    (56.484, 10.55, (1.497, 81.5)),
    (381.471, 0.15, None),
    (54.999, 5.71, (1.91082, 35.3)),  # 5
    (96.809, 5.85, None),
    (190.264, 2.4, (1.738, 32.3)),
    (33.171, 30.83, None),
    (102.541, 1.2, (1.62588, 35.7)),
    (31.268, 6.83, (1.7725, 49.6)),  # 10
    (269.228, 3.57, None),
    (INF, 1.5, None),  # 12: stop
    (65.441, 3.43, (1.883, 40.8)),
    (246.305, 2.0, None),
    (168.998, 1.0, (1.883, 40.8)),  # 15
    (32.232, 5.22, None),
    (-40.462, 5.07, (1.80809, 22.8)),
    (-18.896, 1.0, (1.72047, 34.7)),
    (114.908, 2.46, None),
    (83.409, 9.28, (1.60311, 60.6)),  # 20
    (-24.529, 1.2, (1.84666, 23.8)),
    (-40.723, 0.15, None),
    (104.186, 4.12, (1.84666, 23.9)),
    (-900.15, 53.95, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-6")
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

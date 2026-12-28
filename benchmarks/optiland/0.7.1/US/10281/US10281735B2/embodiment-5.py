"""US10281735B2/embodiment-5: camera lens, 9 elements, 36.04 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 36.04 / 1.4
HALF_FIELD = 20.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 1.5, (1.51633, 64.1)),  # 1
    (INF, 0.5, None),
    (34.866, 3.5, (1.7725, 49.6)),
    (480.762, 0.15, None),
    (20.295, 3.58, (1.83481, 42.7)),  # 5
    (37.308, 0.92, None),
    (74.198, 1.65, (1.68893, 31.1)),
    (13.79, 5.97, None),
    (INF, 4.54, None),  # 9: stop
    (-13.103, 1.56, (1.72825, 28.5)),  # 10
    (-90.888, 4.29, (1.59282, 68.6)),
    (-17.956, 0.15, None),
    (-195.138, 2.88, (1.883, 40.8)),
    (-26.616, 0.15, None),
    (40.874, 1.41, (1.804, 46.6)),  # 15
    (53.62, 1.8, None),
    (77.083, 2.97, (1.58913, 61.1)),
    (-43.43, 1.69, None),
    (-35.296, 1.06, (1.53172, 48.8)),
    (117.415, 18.3, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10281735B2/embodiment-5")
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

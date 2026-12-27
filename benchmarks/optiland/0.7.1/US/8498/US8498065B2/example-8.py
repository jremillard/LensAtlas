"""US8498065B2/example-8: camera lens, 7 elements, 51.62 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.62 / 1.44
HALF_FIELD = 23.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.9292, 5.2, (1.834807, 42.71)),  # 1
    (250.9282, 0.1, None),
    (25.5456, 4.5, (2.0033, 28.27)),
    (37.7633, 1.8, None),
    (40.4696, 2.0, (1.80809, 22.79)),  # 5
    (17.5981, 9.3, None),
    (INF, 7.7, None),  # 7: stop
    (-17.8081, 1.8, (1.84666, 23.78)),
    (-205.7528, 6.0, (1.788001, 47.37)),
    (-27.6209, 0.2, None),  # 10
    (-110.8983, 5.5, (1.804, 46.57)),
    (-31.7495, 0.1, None),
    (136.7328, 3.0, (2.0033, 28.27)),
    (-375.0666, 38.930277, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498065B2/example-8")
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

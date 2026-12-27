"""US9488800B2/example-3: wide-angle lens, 14 elements, 24.28 mm, f/4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 24.28 / 4.95
HALF_FIELD = 52.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.0, 5.85, (1.7725, 49.6)),  # 1
    (87.985, 0.16, None),
    (30.776, 1.68, (1.95906, 17.5)),
    (15.91, 6.57, None),
    (38.462, 1.3, (1.883, 40.8)),  # 5
    (16.532, 3.66, None),
    (47.455, 1.2, (1.883, 40.8)),
    (25.794, 1.97, None),
    (100.003, 18.61, (1.60342, 38)),
    (-26.507, 0.16, None),  # 10
    (-51.626, 6.96, (1.7495, 35.3)),
    (20.0, 0.18, None),
    (23.064, 5.2, (2.00272, 19.3)),
    (-10.819, 1.0, (1.94595, 18)),
    (-131.867, 2.7, None),  # 15
    (INF, 11.1, None),  # 16: stop
    (-213.193, 1.0, (1.804, 46.6)),
    (66.347, 0.16, None),
    (25.041, 4.5, (1.58144, 40.7)),
    (-50.688, 0.2, None),  # 20
    (202.058, 1.13, (2.00069, 25.5)),
    (17.599, 13.44, (1.497, 81.6)),
    (-14.521, 1.25, (1.883, 40.8)),
    (-30.441, 0.16, None),
    (-86.737, 6.54, (1.618, 63.4)),  # 25
    (-25.346, 57.0, None),
    (INF, 1.74, (1.5168, 64.2)),
    (INF, 2.899819, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9488800B2/example-3")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

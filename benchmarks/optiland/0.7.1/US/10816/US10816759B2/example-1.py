"""US10816759B2/example-1: camera lens, 6 elements, 5.03 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.03 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.4995, 0.8, (1.651, 56.24)),  # 1
    (3.6028, 2.4528, None),
    (-76.9928, 1.9551, (1.83481, 42.72)),
    (-13.1166, 0.15, None),
    (5.4057, 3.0, (2.001, 29.13)),  # 5
    (-13.9521, 0.2, None),
    (INF, 0.2, None),  # 7: stop
    (-9.2839, 0.6, (2.1042, 17.02)),
    (4.8094, 0.42, None),
    (INF, 2.2, (1.883, 40.76)),  # 10
    (-6.234, 0.15, None),
    (7.6932, 2.2102, (1.6993, 51.11)),
    (INF, 3.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.4946, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10816759B2/example-1")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))

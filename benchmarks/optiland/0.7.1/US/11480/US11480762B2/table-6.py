"""US11480762B2/table-6: infrared lens, 8 elements, 25 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.9  # um
STOP = 10
EPD = 25 / 1.4

ROWS = [  # radius, thickness, index at the wavelength
    (-56.847, 2.0, 1.73608),  # 1
    (33.615, 9.84, None),
    (-179.533, 4.0, 1.73608),
    (-41.925, 1.66, None),
    (32.476, 7.0, 1.82807),  # 5
    (-137.793, 0.5, None),
    (19.667, 6.26, 1.73608),
    (375.032, 3.0, 1.8843),
    (16.055, 3.33, None),
    (INF, 2.04, None),  # 10: stop
    (-29.993, 2.0, 1.8843),
    (25.595, 1.85, None),
    (75.691, 5.0, 1.73608),
    (-25.1, 1.0, None),
    (24.862, 5.0, 1.73608),  # 15
    (-262.584, 12.5, None),
    (INF, 1.0, 1.45175),
    (INF, 2.5, None),
    (INF, 0.5, 1.45175),
    (INF, 2.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480762B2/table-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=IdealMaterial(glass) if glass else "air",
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass if glass else 1) for _, t, glass in ROWS[15:-1])
print(json.dumps(out))

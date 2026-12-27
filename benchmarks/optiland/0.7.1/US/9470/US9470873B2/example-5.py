"""US9470873B2/example-5: camera lens, 15 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.33402, 0.1711, (1.83481, 42.73)),  # 1
    (-48.93901, 0.0069, None),
    (1.55268, 0.0759, (1.497, 81.54)),
    (0.68495, 0.3327, None),
    (-2.12081, 0.0517, (1.84661, 23.78)),  # 5
    (1.21855, 0.3347, None),
    (-2.70673, 0.2152, (1.90366, 31.32)),
    (-1.47883, 0.1355, None),
    (1.40344, 0.1655, (1.90366, 31.32)),
    (92.44075, 0.2028, None),  # 10
    (-10.94866, 0.0517, (1.57501, 41.5)),
    (1.82655, 0.1391, None),
    (-1.30215, 0.0533, (1.84661, 23.78)),
    (-3.5851, 0.1054, (1.497, 81.54)),
    (-1.70774, 0.0069, None),  # 15
    (-10.07788, 0.1179, (1.84661, 23.78)),
    (-1.65891, 0.0793, None),
    (INF, 0.2299, None),  # 18: stop
    (3.24109, 0.0842, (1.804, 46.57)),
    (-15.80457, 0.2405, None),  # 20
    (11.06169, 0.0414, (1.62588, 35.7)),
    (1.15339, 0.0512, None),
    (2.78348, 0.3185, (1.497, 81.54)),
    (-0.64664, 0.0939, (1.84661, 23.78)),
    (-1.39621, 0.0069, None),  # 25
    (-13.11757, 0.0727, (1.57099, 50.8)),
    (-3.33589, 0.376, None),
    (-257.55638, 0.1632, (1.58913, 61.14)),
    (-1.45735, 0.8768, None),
    (INF, 0.0793, (1.51633, 64.14)),  # 30
    (INF, 0.2759, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9470873B2/example-5")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))

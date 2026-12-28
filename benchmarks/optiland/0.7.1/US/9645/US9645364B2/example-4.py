"""US9645364B2/example-4: wide-angle lens, 9 elements, 1 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 1 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.2695, 0.362, (2.001, 29.13)),  # 1
    (3.9063, 1.4534, None),
    (8.2551, 0.2877, (1.7725, 49.6)),
    (2.3345, 1.621, None),
    (-36.767, 0.2877, (1.59349, 67)),  # 5
    (3.07, 1.5382, None),
    (5.3464, 1.7259, (1.85478, 24.8)),
    (-5.9516, 0.3684, None),
    (-4.4423, 1.6555, (1.54072, 47.23)),
    (7.4541, 0.0602, None),  # 10
    (INF, 0.038, None),  # 11: stop
    (5.6561, 1.2398, (1.437, 95.1)),
    (-1.1961, 0.5234, (1.84666, 23.78)),
    (-1.8749, 0.1209, None),
    (3.5117, 1.0061, (1.84666, 23.78)),  # 15
    (1.7785, 2.0944, (1.618, 63.33)),
    (-20.3091, 0.1798, None),
    (INF, 0.5394, (1.5168, 64.2)),
    (INF, 1.5008, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9645364B2/example-4")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))

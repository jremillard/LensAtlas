"""US9645364B2/example-3: wide-angle lens, 10 elements, 1 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 1 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.715, 0.5788, (1.90366, 31.31)),  # 1
    (3.5608, 1.3343, None),
    (8.8901, 0.2861, (1.85026, 32.27)),
    (2.465, 1.6807, None),
    (-6.3968, 0.371, (1.618, 63.33)),  # 5
    (4.1489, 1.0731, None),
    (16.2728, 1.4308, (1.80518, 25.42)),
    (-8.7085, 0.0361, None),
    (7.6986, 1.0062, (1.8061, 40.93)),
    (-7.6986, 0.9406, None),  # 10
    (-5.3978, 0.5364, (1.6968, 55.53)),
    (25.4152, 0.6392, None),
    (INF, 0.0358, None),  # 13: stop
    (5.0061, 1.1868, (1.437, 95.1)),
    (-1.4716, 0.0358, None),  # 15
    (-1.4143, 0.5365, (1.84666, 23.78)),
    (-2.1751, 0.0715, None),
    (4.3163, 0.9548, (1.84666, 23.78)),
    (1.767, 1.0731, (1.618, 63.33)),
    (-9.6984, 0.1788, None),  # 20
    (INF, 0.5365, (1.5168, 64.2)),
    (INF, 1.8807, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9645364B2/example-3")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))

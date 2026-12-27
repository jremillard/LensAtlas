"""US10788653B2/example-3: telephoto lens, 11 elements, 48.504 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 48.504 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.93229, 4.641, (1.56585, 42.65)),  # 1
    (533.63772, 0.2, None),
    (20.1795, 2.904, (1.69228, 56.89)),
    (44.42156, 1.01, (1.54934, 55.62)),
    (11.03562, 5.417, None),  # 5
    (INF, 6.563, None),  # 6: stop
    (-11.3307, 3.643, (1.8049, 32.24)),
    (119.54281, 4.318, (1.497, 81.54)),
    (-18.5293, 1.061, None),
    (-119.93787, 3.929, (1.59522, 67.73)),  # 10
    (-18.43767, 0.2, None),
    (86.60998, 2.464, (1.70508, 56.25)),
    (-99.34469, 0.2, None),
    (31.56318, 2.578, (1.70483, 56.26)),
    (120.87796, 2.432, None),  # 15
    (53.75975, 1.0, (1.90366, 31.31)),
    (13.86273, 4.525, None),
    (108.54421, 2.47, (1.95906, 17.47)),
    (-117.86384, 11.379, None),
    (-22.5728, 6.0, (1.74697, 53.3)),  # 20
    (-17.35146, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 7.432, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10788653B2/example-3")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))

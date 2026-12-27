"""US9423592B2/example-2: telephoto lens, 11 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.0017, 7.47, (1.58913, 61.14)),  # 1
    (-552.9237, 0.07, None),
    (45.1294, 5.92, (1.497, 81.54)),
    (95.9944, 3.24, None),
    (703.2845, 2.26, (1.51742, 52.43)),  # 5
    (26.8669, 9.65, (1.497, 81.54)),
    (118.46, 0.07, None),
    (34.6741, 2.23, (1.6398, 34.46)),
    (24.9221, 7.88, None),
    (INF, 5.89, None),  # 10: stop
    (-53.819, 2.24, (1.48749, 70.23)),
    (20.4388, 9.82, (1.497, 81.54)),
    (-81.548, 2.99, None),
    (83.259, 11.13, (1.58913, 61.14)),
    (-133.8019, 2.97, None),  # 15
    (33.4093, 4.72, (1.92286, 20.88)),
    (20.8144, 4.45, None),
    (-61.3653, 1.48, (1.497, 81.54)),
    (36.7624, 3.43, None),
    (35.5866, 3.94, (1.8044, 39.59)),  # 20
    (-140.2811, 21.14, None),
    (INF, 1.71, (1.51633, 64.14)),
    (INF, 3.68, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423592B2/example-2")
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

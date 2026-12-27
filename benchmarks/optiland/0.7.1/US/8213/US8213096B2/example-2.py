"""US8213096B2/example-2: camera lens, 11 elements, 34.71 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 34.71 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (162.044, 2.42, (1.75519, 27.5)),  # 1
    (1370.158, 0.2, None),
    (26.391, 4.47, (1.497, 81.6)),
    (301.416, 0.2, None),
    (25.288, 4.9, (1.618, 63.3)),  # 5
    (56.743, 2.35, None),
    (95.884, 5.0, (1.72046, 34.7)),
    (10.288, 6.88, None),
    (INF, 1.0, None),  # 9: stop
    (-12.618, 2.0, (1.51633, 64.1)),  # 10
    (47.187, 10.54, (1.497, 81.6)),
    (-17.789, 3.25, None),
    (67.659, 2.0, (1.48749, 70.2)),
    (31.752, 8.62, (1.43857, 95)),
    (-27.667, 0.73, None),  # 15
    (29.79, 8.88, (1.497, 81.6)),
    (-1942.561, 1.58, None),
    (36.22, 10.17, (1.497, 81.6)),
    (-27.002, 1.5, (1.7495, 35.3)),
    (60.029, 7.0, None),  # 20
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 2.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8213096B2/example-2")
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

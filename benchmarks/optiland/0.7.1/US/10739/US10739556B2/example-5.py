"""US10739556B2/example-5: telephoto lens, 16 elements, 242.543 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 242.543 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (438.63112, 4.341, (1.48749, 70.24)),  # 1
    (-438.63112, 0.247, None),
    (92.49952, 9.151, (1.497, 81.54)),
    (-281.77308, 1.944, (1.6516, 58.62)),
    (199.52458, 2.02, None),  # 5
    (51.99674, 2.104, (1.51742, 52.43)),
    (35.05062, 10.529, (1.497, 81.54)),
    (100.42818, 9.278, None),
    (58.2823, 4.403, (1.90366, 31.31)),
    (128.78569, 2.008, (1.8061, 40.93)),  # 10
    (35.51925, 16.124, None),
    (40.13445, 2.005, (1.60562, 43.71)),
    (28.70635, 7.324, (1.43387, 95.18)),
    (438.63092, 8.543, None),
    (INF, 3.724, None),  # 15: stop
    (357.14738, 1.02, (1.8515, 40.78)),
    (50.57626, 3.094, None),
    (-79.4234, 0.977, (1.72916, 54.09)),
    (35.36718, 3.249, (1.84666, 23.78)),
    (110.50728, 6.394, None),  # 20
    (152.50777, 2.635, (1.89286, 20.36)),
    (48.23139, 7.735, (1.67003, 47.2)),
    (-107.6679, 19.429, None),
    (117.69688, 6.666, (1.60342, 38.03)),
    (-85.7764, 16.518, None),  # 25
    (-108.12557, 1.484, (1.72916, 54.68)),
    (-1000.01947, 68.82, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.032, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739556B2/example-5")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
print(json.dumps(out))

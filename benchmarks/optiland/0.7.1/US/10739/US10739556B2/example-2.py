"""US10739556B2/example-2: telephoto lens, 16 elements, 242.544 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 242.544 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (438.63112, 4.34, (1.48749, 70.24)),  # 1
    (-438.63112, 0.244, None),
    (89.95142, 9.222, (1.497, 81.54)),
    (-298.18291, 1.922, (1.6516, 58.62)),
    (189.06449, 1.324, None),  # 5
    (52.16875, 2.092, (1.51742, 52.43)),
    (35.05016, 10.532, (1.497, 81.54)),
    (100.55785, 9.937, None),
    (58.28024, 4.408, (1.90366, 31.31)),
    (129.32334, 1.964, (1.8061, 40.93)),  # 10
    (34.9722, 16.562, None),
    (41.53249, 2.37, (1.56732, 42.82)),
    (29.4647, 0.046, None),
    (29.48842, 7.089, (1.43875, 94.66)),
    (438.63098, 8.547, None),  # 15
    (INF, 3.627, None),  # 16: stop
    (357.14221, 1.016, (1.8515, 40.78)),
    (51.12345, 3.011, None),
    (-79.73545, 0.952, (1.72916, 54.09)),
    (35.01621, 3.27, (1.84666, 23.78)),  # 20
    (109.09694, 6.35, None),
    (133.17181, 2.622, (1.89286, 20.36)),
    (46.22734, 7.821, (1.67003, 47.2)),
    (-109.33289, 19.772, None),
    (126.83421, 5.393, (1.60342, 38.03)),  # 25
    (-83.30638, 16.677, None),
    (-105.35018, 1.84, (1.72916, 54.68)),
    (-1000.19429, 68.826, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.029, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739556B2/example-2")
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
print(json.dumps(out))

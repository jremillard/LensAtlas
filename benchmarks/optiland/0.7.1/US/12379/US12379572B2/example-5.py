"""US12379572B2/example-5: telephoto lens, 15 elements, 291.01 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 291.01 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (216.96166, 7.75, (1.48749, 70.44)),  # 1
    (INF, 50.0, None),
    (186.0849, 6.75, (1.48749, 70.44)),
    (INF, 37.5, None),
    (87.89544, 9.543, (1.437, 95.1)),  # 5
    (-397.86542, 1.5, (1.7495, 35.33)),
    (163.83028, 9.79, None),
    (38.48214, 10.094, (1.437, 95.1)),
    (98.66113, 1.766, (1.65412, 39.68)),
    (36.0802, 9.732, None),  # 10
    (-214.44123, 1.26, (1.7888, 28.43)),
    (114.75999, 4.152, (1.92286, 20.88)),
    (-501.26797, 19.335, None),
    (71.87029, 4.427, (1.48749, 70.44)),
    (INF, 2.741, None),  # 15
    (127.41994, 2.517, (2.001, 29.13)),
    (653.97054, 1.01, (1.6727, 32.17)),
    (51.11743, 5.221, None),
    (INF, 16.244, None),  # 19: stop
    (118.49525, 4.328, (1.84666, 23.78)),  # 20
    (-42.25253, 1.01, (1.83481, 42.74)),
    (61.76817, 1.405, None),
    (375.82846, 1.0, (1.98613, 16.48)),
    (87.45955, 5.231, None),
    (98.60823, 3.097, (1.90043, 37.37)),  # 25
    (-256.54078, 62.379, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 2.393, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12379572B2/example-5")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))

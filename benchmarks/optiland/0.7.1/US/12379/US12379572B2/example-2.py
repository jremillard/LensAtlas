"""US12379572B2/example-2: telephoto lens, 15 elements, 290.926 mm, f/4.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 290.926 / 4.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (229.05819, 3.94, (1.48749, 70.24)),  # 1
    (INF, 50.039, None),
    (157.28918, 5.815, (1.48749, 70.44)),
    (INF, 27.5, None),
    (78.79379, 6.303, (1.43875, 94.66)),  # 5
    (-664.3874, 2.26, (1.61293, 36.96)),
    (120.85248, 10.931, None),
    (36.23141, 5.271, (1.43875, 94.94)),
    (57.94102, 1.51, (1.64769, 33.84)),
    (34.42606, 6.94, None),  # 10
    (-463.6725, 1.26, (1.7888, 28.43)),
    (91.34182, 2.786, (1.92286, 20.88)),
    (549.29784, 17.492, None),
    (79.13268, 3.337, (1.48749, 70.44)),
    (INF, 21.96, None),  # 15
    (INF, 2.0, None),  # 16: stop
    (207.43313, 3.119, (1.86966, 20.02)),
    (-61.49828, 1.01, (1.54814, 45.78)),
    (35.4571, 3.719, None),
    (-50.68199, 0.8, (1.834, 37.21)),  # 20
    (116.39442, 3.308, None),
    (85.3724, 1.0, (1.84666, 23.78)),
    (43.35052, 3.792, (1.56883, 56.36)),
    (-62.16924, 28.407, None),
    (150.43571, 2.413, (1.61293, 36.96)),  # 25
    (-178.50209, 59.772, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 2.378, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12379572B2/example-2")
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

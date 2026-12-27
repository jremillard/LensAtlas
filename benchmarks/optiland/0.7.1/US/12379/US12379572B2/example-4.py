"""US12379572B2/example-4: telephoto lens, 13 elements, 581.587 mm, f/6.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 581.587 / 6.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (279.84919, 5.87, (1.48749, 70.44)),  # 1
    (INF, 59.296, None),
    (358.02786, 3.644, (1.48749, 70.44)),
    (INF, 62.5, None),
    (111.41414, 7.583, (1.437, 95.1)),  # 5
    (-466.45152, 3.01, (1.61293, 36.96)),
    (156.05625, 25.0, None),
    (48.53881, 3.548, (1.437, 95.1)),
    (61.41312, 1.01, (1.64769, 33.84)),
    (48.05859, 87.128, None),  # 10
    (111.80283, 3.146, (1.48749, 70.44)),
    (INF, 1.288, None),
    (157.75606, 3.664, (1.86966, 20.02)),
    (-78.91325, 0.971, (1.54814, 45.78)),
    (72.99165, 3.895, None),  # 15
    (-84.0455, 1.5, (1.834, 37.21)),
    (139.94635, 25.0, None),
    (493.43235, 3.988, (1.84666, 23.78)),
    (95.2857, 4.004, (1.56883, 56.36)),
    (-89.07717, 20.908, None),  # 20
    (INF, 89.143, None),  # 21: stop
    (117.64207, 1.344, (1.61293, 36.96)),
    (140.04873, 57.314, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 2.304, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12379572B2/example-4")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))

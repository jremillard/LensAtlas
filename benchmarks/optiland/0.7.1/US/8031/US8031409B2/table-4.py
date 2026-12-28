"""US8031409B2/table-4: telephoto lens, 14 elements, 85 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 85 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (94.5503, 4.0, (1.772499, 49.6)),  # 1
    (-102.5923, 0.1, None),
    (40.3226, 3.0, (1.603112, 60.64)),
    (161.8931, 1.2, None),
    (-198.2614, 1.3, (1.717362, 29.52)),  # 5
    (25.8028, 3.5, (1.743997, 44.78)),
    (260.612, 2.48182, None),
    (51.7013, 1.3, (1.5168, 64.12)),
    (20.5649, 3.3, None),
    (-38.0996, 1.3, (1.5168, 64.12)),  # 10
    (29.0031, 1.7, (1.84666, 23.78)),
    (55.4855, 17.57212, None),
    (INF, 16.2106, None),  # 13: stop
    (396.7224, 2.5, (1.49782, 82.56)),
    (-69.1295, 0.1, None),  # 15
    (34.9897, 1.3, (1.84666, 23.78)),
    (19.904, 4.5, (1.607379, 56.81)),
    (-66.9784, 3.38562, None),
    (477.6668, 1.3, (1.834, 37.16)),
    (18.0165, 2.5, (1.84666, 23.78)),  # 20
    (30.7025, 7.52193, None),
    (-23.029, 1.5, (1.518229, 58.9)),
    (-42.6798, 0.1, None),
    (70.7338, 3.5, (1.785896, 44.2)),
    (-80.8632, 43.26878, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8031409B2/table-4")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

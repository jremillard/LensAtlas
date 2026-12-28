"""US8199408B2/table-3: microscope objective, 15 elements, 5.013 mm, NA 1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.5299

ROWS = [  # radius, thickness, index
    (9.47184, 3.1, 1.83481),  # 1
    (36.64293, 4.077, 1.56384),
    (4.90844, 3.623, None),
    (-5.56244, 5.511, 1.56384),
    (50.0, 4.1, 1.43425),  # 5
    (-7.68165, 0.15, None),
    (-10.84608, 1.0, 1.816),
    (22.50935, 6.2, 1.43385),
    (-10.76207, 0.15, None),
    (16.52039, 8.1, 1.43385),  # 10
    (-11.70822, 1.0, 1.816),
    (-41.25503, 1.1, None),
    (18.27314, 7.0, 1.43385),
    (-20.0337, 1.0, 1.816),
    (-37.39913, 0.15, None),  # 15
    (16.91853, 8.0, 1.49782),
    (-11.51758, 1.0, 1.51742),
    (-451.83977, 0.15, None),
    (6.82271, 2.9, 1.5924),
    (8.24295, 0.1, None),  # 20
    (3.94616, 3.739, 1.83481),
    (2.0, 0.6, 1.4585),
    (100.0, 0.6, 1.33249),
    (INF, 0.17, 1.52216),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US8199408B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

"""US895045A/library-a: early four-element anastigmat, f/12.5. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.5, 2.9, (1.6489, 25.45)),
    (5.8, 1.3, (1.6031, 28.99)),
    (18.6, 1.5, None),
    (INF, 1.5, None),  # stop
    (-12.8, 1.1, (1.5154, 42.55)),
    (18.6, 1.8, (1.6112, 41.32)),
    (-14.3, 98.28319721, None),
]

lens = Optic("US895045A/library-a")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 4,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 12.5)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(D, is_primary=True)
print(json.dumps({"f": float(np.ravel(lens.paraxial.f2())[0])}))

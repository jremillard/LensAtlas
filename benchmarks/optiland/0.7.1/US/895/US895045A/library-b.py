"""US895045A/library-b: early four-element anastigmat, f/12.5. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.3, 2.8, (1.6042, 33.56)),
    (6.5, 1.86, (1.5639, 40.49)),
    (17.2, 1.4, None),
    (INF, 1.4, None),  # stop
    (-18.6, 1.4, (1.5101, 46.3)),
    (24.2, 1.86, (1.6211, 47.85)),
    (-20.4, 93.52433473, None),
]

lens = Optic("US895045A/library-b")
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

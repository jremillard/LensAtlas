"""US2031792A/library-b: slightly asymmetric wide-angle lens of the Topogon type. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)

CROWN, FLINT = (1.6185, 60.5), (1.7261, 29.0)
ROWS = [  # radius, thickness, (index, Abbe number) or None
    (12.63, 4.89, CROWN),
    (17.7, 0.02, None),
    (10.05, 0.5, FLINT),
    (8.29, 7.69, None),
    (INF, 7.69, None),  # stop
    (-8.29, 0.5, FLINT),
    (-10.05, 0.02, None),
    (-18.95, 5.07, CROWN),
    (-12.93, 60.45531337, None),
]

lens = Optic("US2031792A/library-b")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 5,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 12.5)
lens.fields.set_type("angle")
for angle in (0, 30, 45):
    lens.fields.add(y=angle)
for w in WAVES:
    lens.wavelengths.add(w, is_primary=w == WAVES[1])

print(json.dumps({"f": float(np.ravel(lens.paraxial.f2())[0])}))

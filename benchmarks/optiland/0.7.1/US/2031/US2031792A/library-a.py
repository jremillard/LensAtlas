"""US2031792A/library-a: symmetric wide-angle lens of the Topogon type. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)

CROWN, FLINT = (1.6201, 60.4), (1.7172, 29.5)
ROWS = [  # radius, thickness, (index, Abbe number) or None
    (11.25, 4.44, CROWN),
    (16.55, 0.02, None),
    (9.094, 0.5, FLINT),
    (7.35, 6.49, None),
    (INF, 6.49, None),  # stop
    (-7.35, 0.5, FLINT),
    (-9.094, 0.02, None),
    (-16.55, 4.44, CROWN),
    (-11.25, 51.94152138, None),
]

lens = Optic("US2031792A/library-a")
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

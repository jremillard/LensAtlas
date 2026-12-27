"""US12601898B2/example-3: 14-element telephoto lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD = 11.1

ROWS = [  # radius, thickness, glass
    (47.8459, 1.6901, (1.91082, 35.25)),
    (118.7353, 0.241, None),
    (20.807, 3.1975, (1.497, 81.54)),
    (143.8807, 1.1299, None),
    (-58.5372, 1.1918, (1.744, 44.9)),
    (63.8317, 2.5103, (1.61772, 49.81)),
    (-48.7631, 0.9732, None),
    (36.1443, 1.5576, (1.91082, 35.25)),
    (12.5191, 2.9269, (1.497, 81.54)),
    (161.853, 1.1838, None),
    (INF, 1.1838, None),
    (32.6928, 3.9614, (1.58267, 46.61)),
    (-145.3491, 0.7893, (1.72916, 54.67)),
    (21.1745, 5.6462, None),
    (-36.1318, 1.407, (2.0033, 28.32)),
    (-14.1613, 1.1915, (1.816, 46.55)),
    (33.4598, 2.1918, None),
    (27.9021, 2.9994, (1.57957, 53.74)),
    (-18.1158, 1.1837, (1.717, 47.92)),
    (2482.915, 9.3643, None),
    (62.7554, 3.6648, (1.77047, 29.74)),
    (-47.5902, 13.2688, None),
    (-22.6381, 1.1042, (1.94595, 17.98)),
    (-48.726, 22.314, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.030512, None),
]

lens = Optic("US12601898B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 11,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 106.55 / 6.49)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

f = float(np.ravel(lens.paraxial.f2())[0])
ih = abs(float(np.ravel(lens.trace_generic(0, 1, 0, 0, D).y)[0]))
print(json.dumps({"f": f, "ih": ih}))

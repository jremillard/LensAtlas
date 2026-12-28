"""US11899278B2/example-2: 13-element f/1.85 telephoto lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.892, 7.9909, (1.61997, 63.88)),
    (107.622, 0.4, None),
    (47.657, 13.5, (1.437, 95.1)),
    (211.563, 1, None),
    (156.897, 2.5, (1.673, 38.26)),
    (35.791, 2.075729657, None),
    (39.725, 10.29014461, (1.61997, 63.88)),
    (127.161, 0.5, None),
    (77.395, 5.7859, (1.58313, 59.38)),
    (394.59, 2, None),
    (137.766, 3.423, (1.94595, 17.98)),
    (INF, 1.9, (1.673, 38.26)),
    (35.702, 4.1817, None),
    (92.537, 1.6, (1.64769, 33.84)),
    (57.085, 17.994, None),
    (INF, 16.3845, None),  # stop
    (115.346, 1.25, (1.8, 29.84)),
    (46.222, 5.5, (1.72916, 54.67)),
    (-143.73, 5.0873, None),
    (-176.222, 10, (1.7495, 35.33)),
    (-35.941, 1.29, (1.51742, 52.15)),
    (-899.444, 5, None),
    (-66.014, 1.28, (1.6968, 55.46)),
    (-439.292, 18.05, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 1, None),
]

ASPHERES = {  # K, A4, A6, A8, A10
    9: (0.0, -1.762104e-06, -3.056544e-10, 1.29602e-13, 6.42518e-17),
}


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11899278B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {"surface_type": "even_asphere", "conic": conic, "coefficients": [0.0, *terms]}
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 16,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 130.967 / 1.85)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=9.38)
lens.wavelengths.add(D, is_primary=True)

lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2()), "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y))}
print(json.dumps(out))

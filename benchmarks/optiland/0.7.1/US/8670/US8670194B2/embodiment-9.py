"""US8670194B2/embodiment-9: 7-element f/2.48 camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.5518, 0.5, (1.48749, 70.4)),
    (8.0633, 5.1633, None),
    (-58.3081, 0.5, (1.48749, 70.4)),
    (12.5648, 2.1065, (1.83481, 42.7)),
    (-44.7621, 0.8978, None),
    (INF, 2.5, None),  # stop
    (INF, 2.6414, None),
    (-6.6206, 0.5, (1.78472, 25.7)),
    (-210.765, 2.5165, (1.772, 50)),
    (-7.5955, 1.9168, None),
    (33.1892, 2.9546, (1.772, 50)),
    (-16.4888, 1.2, None),
    (-22.2666, 0.7, (1.80359, 40.8)),
    (-99.9174, 14.802195, None),
]

ASPHERES = {  # K, A4, A6, A8, A10
    11: (0.0, -5.59e-06, -1.27e-06, 2.7e-08, -1.75e-10),
    12: (0.0, 1.53e-04, -3.17e-06, 4.67e-08, -2.88e-10),
    13: (0.0, 1.11e-04, -2.04e-06, 2.35e-08, -1.7e-10),
}
CONICS = {10: -0.119}


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {"surface_type": "even_asphere", "conic": conic, "coefficients": [0.0, *terms]}
    elif i in CONICS:
        extra = {"conic": CONICS[i]}
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 6,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 14.324 / 2.48)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=37.6271)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2())}
y, u = lens.paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))

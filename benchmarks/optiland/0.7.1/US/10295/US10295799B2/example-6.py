"""US10295799B2/example-6: miniature camera lens, 4 elements, 6.65 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.65 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.8883, 2.5, (1.90366, 31.31)),  # 1
    (INF, 0.4, None),
    (-4.7934, 0.6, (1.6336, 23.61)),
    (4.8842, 0.3, None),
    (INF, 0.7, None),  # 5: stop
    (-4.0654, 1.0847, (1.53114, 55.44)),
    (-3.5571, 0.1, None),
    (2.8428, 1.5, (1.53114, 55.44)),
    (INF, 1.0, None),
    (INF, 1.0, (1.5168, 64.2)),  # 10
    (INF, 3.0169, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 1.0363246e-02, -4.2958679e-02, 8.9917684e-02, -1.0186628e-01, 5.8271027e-02, -1.3650699e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, -2.0290643e-02, 5.6383804e-02, -1.5294028e-01, 1.3989793e-01, -6.578409e-02, 8.6822728e-03, 6.7583597e-04, 5.9140756e-04, 2.3209329e-04, -4.233163e-05, -7.9657584e-05, -6.5361567e-05, -4.6182607e-05, -6.5316655e-06, 2.3046565e-06, 7.6475159e-06, 4.4187022e-06, -1.6771773e-06),
    7: (-1.0, -6.409094e-02, -1.5552672e-02, 1.540808e-02, 1.0484717e-02, -1.4232545e-02, 3.3420979e-03, 6.3105614e-05, 1.7407024e-05, -8.6609095e-06, -1.0407157e-05, -5.6933173e-06, -2.3887663e-06, -3.1981948e-08, -2.7322915e-07, 4.2510094e-07, 1.8188022e-07, 7.1692034e-08, -5.2825637e-08),
    8: (0.1600226, -5.594452e-02, -3.3923999e-02, 5.6101438e-02, -2.2907571e-02, 1.4616388e-03, 4.5518817e-04, 1.1665155e-04, 1.4234879e-05, -1.8514272e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-4573941.2, -5.0522736e-03, 6.1529074e-03, -8.5663621e-03, -8.0641406e-04, 3.3777702e-03, 1.111867e-04, -3.592334e-04, -2.7573286e-04, 1.2983771e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295799B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))

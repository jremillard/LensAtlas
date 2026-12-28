"""US12724242B2/table-1: wide-angle lens, 8 elements, 5.937 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.937 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.69, None),  # 1: stop
    (-1953.929, 0.388, (1.5891, 61.25)),
    (4.385, 1.653, None),
    (29.476, 1.162, (1.7552, 27.55)),
    (72.748, 3.768, None),  # 5
    (19.469, 3.809, (1.6192, 63.85)),
    (-8.143, 0.703, None),
    (51.936, 3.189, (1.497, 81.59)),
    (-10.89, 0.107, None),
    (-14.525, 0.542, (1.7618, 26.61)),  # 10
    (17.706, 0.541, None),
    (23.167, 2.627, (1.8513, 40.1)),
    (-17.279, 0.116, None),
    (16.818, 4.68, (1.734, 51.49)),
    (-17.208, 0.108, None),  # 15
    (-16.743, 0.915, (1.8467, 23.79)),
    (16.359, 1.873, None),
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 1.845, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (9.898, -5.2643e-04, -3.7881e-06, 7.3542e-07, -6.3346e-08, 2.2864e-09, -3.4393e-11, 2.1856e-15, 1.1945e-16, 2.8708e-18),
    7: (0.083998, 4.4298e-05, -3.8295e-06, 6.1342e-07, -2.8578e-08, 7.2265e-10, -6.4129e-12, -4.6093e-15, -1.9368e-16, -6.7051e-18),
    12: (9.2567, -2.1889e-04, 2.2568e-06, -1.8671e-07, 5.6985e-09, -4.3425e-11, 6.4076e-15, 2.5096e-16, 2.6253e-18, -1.3454e-19),
    13: (-4.5949, -2.205e-05, -7.6684e-07, 8.5361e-08, -2.6389e-09, 6.6962e-11, 1.4775e-14, 6.9632e-17, -2.4894e-18, -3.329e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724242B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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

"""US8094385B2/embodiment-4: camera lens, 8 elements, 51.55 mm, f/1.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent
EPD = 51.55 / 1.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-168.156, 2.0, (1.64769, 33.84)),  # 1
    (55.457, 11.323, None),
    (70.194, 9.854, (1.83481, 42.72)),
    (-155.942, 11.684, None),
    (54.017, 5.077, (1.8042, 46.5)),  # 5
    (123.828, 0.2, None),
    (36.017, 5.245, (1.83481, 42.72)),
    (56.786, 3.97, None),
    (90.783, 1.9, (1.6727, 32.17)),
    (24.235, 8.108, None),  # 10
    (INF, 6.917, None),  # 11: stop
    (-26.06, 1.8, (1.74077, 27.76)),
    (37.821, 11.282, (1.8042, 46.5)),
    (-44.517, 0.2, None),
    (112.316, 6.0, (1.8061, 40.73)),  # 15
    (-60.026, 32.6, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 3.061871, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 2.45088e-06, -6.92726e-10, 2.02333e-12, -1.22132e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8094385B2/embodiment-4")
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

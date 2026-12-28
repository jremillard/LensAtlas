"""US12443007B2/example-2: wide-angle lens, 11 elements, 7.216 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 7.216 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.49041, 1.0, (1.883, 39.22)),  # 1
    (14.54722, 2.0, None),
    (36.50742, 1.945, (1.58313, 59.38)),
    (10.52919, 5.235, None),
    (73.85866, 1.134, (1.497, 81.61)),  # 5
    (9.21745, 6.143, None),
    (-122.2347, 2.0, (1.68948, 31.02)),
    (-24.05731, 1.576, None),
    (195.80335, 5.222, (1.51742, 52.43)),
    (40.62545, 3.386, (1.48749, 70.44)),  # 10
    (-13.89337, 2.349, None),
    (INF, 6.502, None),  # 12: stop
    (42.71303, 1.0, (1.883, 39.22)),
    (10.75653, 2.258, (1.66382, 27.35)),
    (29.2968, 0.1, None),  # 15
    (15.64951, 5.042, (1.4971, 81.56)),
    (-19.77003, 0.1, None),
    (26.02045, 1.0, (1.92119, 23.96)),
    (10.03141, 6.914, (1.497, 81.61)),
    (-29.63771, 9.6, None),  # 20
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.959, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 3.4999385e-04, -1.6332783e-05, -1.6293508e-06, 4.0132127e-08, 9.9620257e-09, -4.4870263e-11, -3.7960007e-11, 9.1164279e-13, 4.7878588e-14),
    4: (0.0, 2.112037e-04, -3.8399732e-06, -2.8835012e-06, 2.0985657e-07, -4.4572765e-08, -5.8327904e-10, 4.5506265e-10, 7.6928615e-12, -1.5083997e-12),
    7: (0.0, -2.4268811e-04, 0.0, 1.5804157e-06, 0.0, 1.4223401e-08, 0.0, -5.2479914e-12, 0.0, 0.0),
    8: (0.0, -1.3781249e-04, 0.0, 1.2978156e-06, 0.0, 4.0911732e-09, 0.0, 9.4452392e-12, 0.0, 0.0),
    16: (0.0, 2.4906463e-05, 0.0, -2.7274631e-07, 0.0, -4.7723308e-10, 0.0, -2.8411922e-11, 0.0, 0.0),
    17: (0.0, 1.1732583e-04, 0.0, -5.0927337e-07, 0.0, 4.1065031e-09, 0.0, -8.5318413e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12443007B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))

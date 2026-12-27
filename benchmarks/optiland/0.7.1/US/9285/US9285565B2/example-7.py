"""US9285565B2/example-7: miniature camera lens, 5 elements, 3.717 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.717 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.46432, 0.583, (1.54488, 54.87)),
    (-28.3117, 0.095, None),
    (-2.62495, 0.26, (1.6335, 23.62)),
    (-11.56547, 0.15, None),  # 5
    (2.79571, 0.271, (1.6335, 23.62)),
    (2.54829, 0.481, None),
    (-3.38258, 0.696, (1.54488, 54.87)),
    (-1.09668, 0.41, None),
    (-24.99118, 0.301, (1.54488, 54.87)),  # 10
    (1.26146, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.481, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-2.1450474, 4.3699688e-02, -3.0519001e-01, 3.8328092e-01, 1.2003337e+01, -6.0450952e+01, 1.2381028e+02, -1.2819098e+02, 9.8700385e+01, -1.5118323e+02, 2.2425116e+02, -1.6869069e+02, 5.2912412e+01, -3.3124227e+00),
    3: (-11.000009, -2.4582782e-01, 2.5696423e+00, -9.3606126e+00, 2.3192375e+01, -5.3342229e+01, 8.3682381e+01, -9.3126414e+00, -2.3825223e+02, 4.4061712e+02, -3.2993233e+02, 6.1916047e+01, 5.0472089e+01, -2.2091086e+01),
    4: (-29.949975, 3.7051389e-01, 1.4847031e-01, -3.659435e+00, 8.5460179e+00, 5.3648186e+00, -5.4126819e+01, 6.3674897e+01, 6.3256346e+01, -1.8913357e+02, 8.9616452e+01, 9.8940583e+01, -1.1720759e+02, 3.4369387e+01),
    5: (-11.000009, 4.0566377e-01, 5.1068006e-01, 1.6152479e+00, -3.4859299e+01, 1.2953182e+02, -1.9223663e+02, 3.6825385e+01, 1.5653303e+02, 1.6691828e+02, -8.6766063e+02, 1.0317774e+03, -5.3026759e+02, 1.0096706e+02),
    6: (-5.5458993, -3.4865066e-01, 2.4456921e+00, -7.0798762e+00, 8.8035943e+00, -2.2188562e+01, 8.7224461e+01, -1.1946412e+02, -9.3340844e+01, 3.6408664e+02, -1.3186882e+02, -4.1182604e+02, 4.8454963e+02, -1.6144262e+02),
    7: (1.3809505, 5.1040449e-02, -1.9317634e+00, 1.4396948e+01, -5.8704946e+01, 1.3190821e+02, -1.4256678e+02, -1.2151871e+01, 2.1740703e+02, -2.1179655e+02, 6.2875385e+00, 1.2190788e+02, -8.3165559e+01, 1.8256344e+01),
    8: (4.2084825, -1.9686042e-01, 4.584222e+00, -2.5569163e+01, 6.4266475e+01, -6.6738653e+01, -2.5336519e+01, 1.3400979e+02, -1.2316529e+02, 3.9307585e+01, -1.7330775e+01, 3.8186821e+01, -2.9089851e+01, 7.0850398e+00),
    9: (-0.67202736, 2.6702753e-01, -2.4631387e-01, -1.177516e+00, 6.1480852e+00, -1.5347199e+01, 2.6257018e+01, -3.2771647e+01, 2.8411291e+01, -1.4627246e+01, 2.0943344e+00, 2.1069186e+00, -1.2109882e+00, 1.994372e-01),
    10: (0.8284603, -5.6418638e-01, 4.0435225e-01, -1.1250427e-01, 1.0077766e+00, -1.7380578e+00, 9.3929921e-01, 4.9950651e-02, -1.5651947e-01, -5.1424699e-02, 8.84366e-02, -3.7121121e-02, 7.4232516e-03, -6.3631744e-04),
    11: (-1.22869598, -9.1420308e-01, 9.2083536e-01, -2.5963673e-01, 1.0005179e-01, -1.8418142e-01, -2.0904559e-02, 1.6152523e-01, -7.5332028e-02, 4.0648679e-05, 6.0855106e-04, 5.2533341e-03, -2.3257134e-03, 2.9097904e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285565B2/example-7")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

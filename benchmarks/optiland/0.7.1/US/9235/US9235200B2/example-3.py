"""US9235200B2/example-3: miniature camera lens, 6 elements, 2.996 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.996 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.55207, 0.275, (1.63351, 23.63)),  # 1
    (2.41639, 0.13, None),
    (INF, 0.07, None),  # 3: stop
    (2.77972, 0.472, (1.54492, 55.89)),
    (-2.97553, 0.477, None),  # 5
    (-1.60013, 0.275, (1.63351, 23.63)),
    (58.41343, 0.07, None),
    (-6.21557, 0.396, (1.54492, 55.89)),
    (-2.37418, 0.078, None),
    (16.37919, 0.645, (1.54492, 55.89)),  # 10
    (-1.08308, 0.141, None),
    (2.17365, 0.4, (1.54492, 55.89)),
    (0.71145, 0.6, None),
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.439, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-0.985563529, -4.0665152e-03, -3.3714155e-02, 2.2573666e-01, -4.6800891e-01, 1.9948274e-01, 5.9309597e-01, -9.238385e-01, 3.8331847e-01),
    2: (-6.5160018, 6.2201425e-03, -1.3578009e-02, 7.1760324e-01, -9.7663917e-01, -3.6875016e+00, 1.5247604e+01, -2.0294338e+01, 9.7055228e+00),
    4: (-13.437747, -2.5644617e-02, 2.7693403e-01, -6.4966757e-01, 1.0019489e+00, -4.4483844e-01, -1.447421e+00, 2.3470907e+00, -1.1909512e+00),
    5: (-0.86420971, 2.2766328e-03, -1.805182e-01, 3.1215774e-03, 1.0260676e-01, -2.1366117e-01, -7.1230535e-01, 1.7279465e+00, -1.1735716e+00),
    6: (-6.2878637, -5.5851446e-02, -7.3820176e-01, 7.575787e-01, -1.3742338e+00, 5.6083293e-01, 3.8372045e+00, -5.9335989e+00, 2.6679003e+00),
    7: (-51.000009, -9.3257124e-02, -1.0219489e+00, 1.8298823e+00, -1.3790737e+00, 5.5650432e-01, -1.7814926e-01, 2.2331641e-01, -1.5605417e-01),
    8: (19.610525, -1.2937049e-01, -2.3328629e-01, -3.5613778e-01, 3.1363791e+00, -3.9809999e+00, 9.4704629e-01, 1.1298323e+00, -5.6680793e-01),
    9: (-13.179338, -1.6678994e-01, 1.0451027e-01, -9.3347604e-01, 1.8608111e+00, -8.4117569e-01, -3.2163284e-01, -3.5717975e-02, 1.9832979e-01),
    10: (-47.388769, -1.270668e-01, -1.2119665e-01, -5.1164961e-02, 2.8155381e-01, -8.1425202e-03, -1.3708264e-01, -5.3132467e-02, 6.0287418e-02),
    11: (-2.4422319, -3.257399e-01, 7.5979481e-01, -7.8688663e-01, 1.6746444e-01, 1.6063432e-01, -7.3343017e-03, -4.3030323e-02, 7.1856483e-03),
    12: (-3.3699678, -3.2036975e-01, 5.0940062e-02, -6.6519033e-02, 2.2904326e-01, -1.7811623e-01, 6.1223608e-02, -9.9887308e-03, 6.2595684e-04),
    13: (-3.9770477, 4.1308481e-02, -3.8153403e-01, 3.8237445e-01, -1.3524578e-01, -1.6862079e-02, 2.7580667e-02, -7.8584591e-03, 7.5621825e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235200B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))

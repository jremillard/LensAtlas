"""US9329363B2/example-3: miniature camera lens, 5 elements, 3.905 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.905 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.104, None),  # 1: stop
    (2.08842, 0.757, (1.54488, 54.87)),
    (-3.14469, 0.111, None),
    (-8.74042, 0.259, (1.63351, 23.63)),
    (3.73938, 0.587, None),  # 5
    (-2.10606, 0.65, (1.54488, 54.87)),
    (-0.87345, 0.1, None),
    (-5.85937, 0.365, (1.63351, 23.63)),
    (-8.78527, 0.137, None),
    (12.2515, 0.25, (1.54488, 54.87)),  # 10
    (1.1117, 0.5, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.773, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-9.950776, -2.8819146e-02, 8.3362242e-01, -2.7256185e+00, 4.0389177e+00, -3.0262431e+00, 7.978998e-01),
    3: (6.9329736, -5.0164136e-02, 2.3163329e-01, -1.6348672e+00, 3.2454399e+00, -2.7247938e+00, 8.4375741e-01),
    4: (15.827837, 4.352414e-02, 3.9015697e-02, -1.108351e+00, 2.0977634e+00, -1.3246539e+00, 2.8967205e-01),
    5: (-19.901273, 1.9164845e-01, -3.0916803e-01, 4.6858552e-01, -6.4277752e-01, 5.8292161e-01, -1.769356e-01),
    6: (-2.9850337, -3.1477853e-02, 5.1375931e-03, 2.5470982e-01, -3.3271463e-01, 1.862958e-01, -4.6412029e-02),
    7: (-3.7786889, -2.0977374e-01, 2.216357e-01, 4.9172891e-02, -2.5695564e-01, 2.8563651e-01, -1.0249762e-01),
    8: (-20.093059, 1.6359632e-01, -3.3225831e-01, 4.0962519e-01, -3.329537e-01, 1.4538486e-01, -2.4992116e-02),
    9: (-0.87557202, 1.7651285e-02, -1.7043629e-01, 3.4368553e-01, -3.0381806e-01, 1.229024e-01, -1.8469478e-02),
    10: (5.4727627, -1.716201e-01, -1.0227498e-01, 3.6571766e-01, -2.7604267e-01, 9.1485325e-02, -1.1636003e-02),
    11: (-5.3760231, -2.9228085e-01, 3.2990842e-01, -1.7295811e-01, 4.623567e-02, -5.1320064e-03, -5.5159155e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329363B2/example-3")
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

"""US10054791B2/example-6: wide-angle lens, 6 elements, 3.328 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.328 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.3777, 1.01, (1.58313, 59.38)),  # 1
    (3.3214, 2.447, None),
    (-14.6002, 1.9, (1.8061, 40.93)),
    (-9.79, 1.59, None),
    (INF, 0.25, None),  # 5: stop
    (10.6791, 0.8, (1.92286, 18.9)),
    (7.459, 2.318, None),
    (8.5434, 2.412, (1.6516, 58.55)),
    (-6.9284, 0.155, None),
    (6.7792, 3.453, (1.497, 81.54)),  # 10
    (-5.3799, 0.572, None),
    (-4.224, 0.8, (1.92286, 18.9)),
    (-20.4123, 3.1282, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0388813, -5.8026923e-05, 1.6829806e-06, 1.124745e-07, 1.8703198e-10, -3.8167564e-11, -2.2944987e-12),
    2: (-0.01972084, -2.8184824e-04, 2.1929698e-05, -2.8553381e-06, -1.0399483e-06, -2.4352323e-08, 1.3279288e-08),
    3: (3.9920557, -2.4637941e-05, -1.4719627e-04, 3.3460159e-05, -2.5241465e-06, -7.1887757e-08, 2.3973346e-08),
    4: (-3.9130832, -1.3499903e-04, 3.5082499e-05, 7.4142118e-06, -2.4316303e-06, 2.3743904e-07, 2.101675e-08),
    8: (-3.4001174, 3.4410756e-04, -9.7140471e-05, -3.0047668e-06, -1.9130765e-06, 3.5028996e-07, -6.0558079e-08),
    9: (-1.066650853, -1.0417861e-04, -5.3433764e-05, 1.1527252e-07, -7.9849999e-07, 6.3559364e-09, -6.9329469e-09),
    10: (-0.58885217, -4.2394618e-05, -4.4436767e-06, 8.0670541e-07, 1.282415e-08, 5.0995653e-10, -5.2398882e-09),
    11: (-0.03189745, 1.7903684e-05, 1.3280146e-05, 6.5988611e-07, -4.0629926e-08, 8.3273147e-09, -6.6713943e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10054791B2/example-6")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

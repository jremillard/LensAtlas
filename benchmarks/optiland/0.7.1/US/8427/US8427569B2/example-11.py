"""US8427569B2/example-11: miniature camera lens, 5 elements, 4.66 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.163, 0.7, (1.5447, 56.2)),  # 1
    (-12.492, 0.02, None),
    (INF, 0.07, None),  # 3: stop
    (4.601, 0.3, (1.632, 23.4)),
    (1.825, 0.43, None),  # 5
    (-12.506, 0.72, (1.5447, 56.2)),
    (-2.735, 0.67, None),
    (-1.668, 0.66, (1.5447, 56.2)),
    (-1.09, 0.56, None),
    (-3.894, 0.45, (1.5447, 56.2)),  # 10
    (2.247, 0.6, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.374489, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.14354, -1.4937e-03, -5.1668e-04, -3.069e-03, 1.9585e-03, 2.3605e-03, -3.6969e-03),
    2: (-2.7713, 2.3422e-02, -6.6611e-03, -1.2764e-03, -2.2454e-03, -1.7472e-02, 3.0397e-03),
    4: (-3.301, -5.2646e-02, 6.1218e-02, -3.6958e-02, -2.8962e-02, -1.9938e-02, 3.7629e-02),
    5: (-5.5216, 2.496e-02, 3.7355e-02, -1.1583e-02, -2.1095e-02, -5.9217e-03, 1.8585e-02),
    6: (-30.0, -3.0159e-02, 1.4241e-03, 2.1189e-02, 4.6808e-03, 2.3785e-03, -3.1313e-03),
    7: (1.1492, -1.5511e-02, 1.4712e-03, 3.409e-04, 1.8102e-03, 3.573e-04, 7.4345e-04),
    8: (-0.025289, -2.0414e-02, 2.1106e-02, 3.0398e-03, -2.0563e-03, 3.3434e-04, 1.4615e-04),
    9: (-2.5566, -7.6664e-02, 2.6939e-02, -1.7333e-03, 9.4557e-05, -3.6312e-05, -3.2167e-06),
    10: (-30.0, -4.0555e-02, 6.9364e-03, -8.5151e-05, -1.2705e-04, 2.248e-05, -1.3347e-06),
    11: (-12.319, -3.1415e-02, 4.5904e-03, -7.2751e-04, 8.2796e-05, -6.1047e-06, 2.1809e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427569B2/example-11")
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

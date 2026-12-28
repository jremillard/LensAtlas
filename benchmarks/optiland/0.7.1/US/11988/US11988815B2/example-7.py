"""US11988815B2/example-7: wide-angle lens, 6 elements, 2.88 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2
HALF_FIELD = 48.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.067, None),  # 1: stop
    (2.1761, 0.4508, (1.535, 55.69)),
    (9.6039, 0.3368, None),
    (13.7102, 0.4685, (1.535, 55.69)),
    (-4.2903, 0.2736, None),  # 5
    (-1.3126, 0.2333, (1.671, 19.24)),
    (-3.1843, 0.0847, None),
    (16.1429, 0.5391, (1.544, 55.93)),
    (-1.9874, 0.0546, None),
    (14.6119, 0.323, (1.671, 19.24)),  # 10
    (7.7714, 0.1226, None),
    (0.8897, 0.4126, (1.614, 25.59)),
    (0.6996, 0.528, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.4228, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.783507, -9.209165e-02, 5.45993e-01, -7.634697e+00, 4.849145e+01, -1.7614e+02, 3.679086e+02, -4.163666e+02, 2.064688e+02, -1.350499e+01),
    3: (0.0, -1.082123e-01, 1.306038e-01, -3.091319e+00, 2.161818e+01, -8.743862e+01, 2.091941e+02, -2.936265e+02, 2.23932e+02, -7.177253e+01),
    4: (0.0, -2.283321e-01, 1.317208e+00, -8.945385e+00, 3.173774e+01, -6.78169e+01, 8.49425e+01, -5.950615e+01, 2.175801e+01, -3.891827e+00),
    5: (0.0, -6.524085e-02, -1.419295e+00, 1.071901e+01, -4.586768e+01, 1.157861e+02, -1.801434e+02, 1.693002e+02, -8.755836e+01, 1.898722e+01),
    6: (0.0, -2.781595e-01, -1.232212e+00, 1.24183e+01, -4.949819e+01, 1.14405e+02, -1.628924e+02, 1.417593e+02, -6.922914e+01, 1.450012e+01),
    7: (0.0, -9.801745e-02, -6.653189e-01, 2.85062e+00, -7.40289e+00, 1.218956e+01, -1.222267e+01, 7.27583e+00, -2.378821e+00, 3.312359e-01),
    8: (0.0, 4.069072e-01, -5.984807e-01, 5.76283e-01, -4.760569e-01, 3.032356e-01, -1.287466e-01, 3.21944e-02, -4.071131e-03, 1.834459e-04),
    9: (0.0, 4.563443e-01, -4.949271e-02, -3.738854e-01, 3.856335e-01, -1.87664e-01, 5.10086e-02, -7.556417e-03, 5.018204e-04, -4.910446e-06),
    10: (-1.08695, 6.563308e-01, -1.088823e+00, 1.046754e+00, -7.148129e-01, 3.406019e-01, -1.073993e-01, 2.09877e-02, -2.281597e-03, 1.049468e-04),
    11: (0.0, 4.983126e-01, -7.764886e-01, 6.344442e-01, -3.586173e-01, 1.422971e-01, -3.797184e-02, 6.369099e-03, -5.99691e-04, 2.402574e-05),
    12: (-2.151403, -1.404751e-01, -1.602695e-01, 3.089106e-01, -2.536001e-01, 1.151599e-01, -3.048336e-02, 4.691531e-03, -3.899332e-04, 1.355303e-05),
    13: (-2.133593, -2.713897e-01, 1.787313e-01, -7.776646e-02, 2.119988e-02, -3.659224e-03, 4.060903e-04, -2.87411e-05, 1.203063e-06, -2.275391e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11988815B2/example-7")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

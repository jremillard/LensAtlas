"""US9285565B2/example-10: miniature camera lens, 5 elements, 3.708 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.708 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.44421, 0.586, (1.54488, 54.87)),
    (53.78641, 0.101, None),
    (-2.72405, 0.251, (1.6335, 23.62)),
    (-10.09408, 0.15, None),  # 5
    (2.79322, 0.262, (1.6335, 23.62)),
    (2.55108, 0.487, None),
    (-3.50125, 0.699, (1.54488, 54.87)),
    (-1.08701, 0.415, None),
    (-46.66913, 0.28, (1.54488, 54.87)),  # 10
    (1.2515, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.511, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-2.3845717, -5.8211698e-02, 6.7753784e-02, 3.5506763e+00, -1.3678647e+01, 1.5089185e+01, 1.1214986e+01, -2.0391922e+01, -4.7465185e+01, 1.0202642e+02, -2.4160517e+01, -8.103586e+01, 7.4797825e+01, -1.9975818e+01),
    3: (-9.3632835, -3.3013149e-01, 2.6883535e+00, -1.1172661e+01, 3.5016663e+01, -9.1841692e+01, 1.5868137e+02, -1.1568424e+02, -7.4287376e+01, 1.5727724e+02, 3.5977771e+01, -2.2325034e+02, 1.6886062e+02, -4.2041289e+01),
    4: (-29.494793, 2.6720138e-01, 2.082191e-01, -7.5873316e+00, 3.4554337e+01, -6.6131858e+01, 3.5691849e+01, 7.2693481e+01, -1.4772049e+02, 1.3739935e+02, -1.3266555e+02, 1.3855439e+02, -8.6291476e+01, 2.1169869e+01),
    5: (-11.000025, 9.612258e-02, 1.5473977e+00, -5.4292358e+00, 7.751233e+00, -2.3311309e+00, 9.886795e-01, -2.7387046e+01, 5.5039135e+01, -1.8867447e+01, -4.4577617e+01, 3.6459936e+01, 7.9164313e+00, -1.1137585e+01),
    6: (-3.5764886, -3.8586529e-01, 1.6654225e+00, -5.5187491e-01, -2.1191997e+01, 5.4049748e+01, -1.0416081e+01, -6.4979136e+01, -1.4658191e+02, 5.3053681e+02, -3.2558494e+02, -3.7458433e+02, 5.5247028e+02, -1.9499425e+02),
    7: (1.274441, -4.9224041e-01, 8.0450651e+00, -6.4790394e+01, 2.7539223e+02, -6.8251471e+02, 9.7874334e+02, -6.9828683e+02, 9.5817633e+01, -6.6755498e+01, 6.3485415e+02, -8.4832653e+02, 4.6391953e+02, -9.5728775e+01),
    8: (-3.9114784, -3.345026e-01, 5.052077e+00, -2.4407788e+01, 4.1098453e+01, 4.9406307e+01, -3.2890621e+02, 5.7698966e+02, -4.2310724e+02, -4.0522612e+01, 3.1436822e+02, -2.3758009e+02, 7.7291249e+01, -9.3710949e+00),
    9: (-0.695288, 4.0723579e-01, -2.141846e+00, 9.7216288e+00, -2.6847226e+01, 4.2043159e+01, -2.907005e+01, -1.2727688e+01, 4.0774588e+01, -2.8100181e+01, 1.6581484e+00, 7.7646166e+00, -4.0293882e+00, 6.5568673e-01),
    10: (8.9170095, -4.5668373e-01, 4.941079e-01, -1.5637042e+00, 6.1854756e+00, -1.2467281e+01, 1.4505197e+01, -1.0046111e+01, 3.3282864e+00, 6.3855058e-01, -1.2018916e+00, 5.4623465e-01, -1.176371e-01, 1.0234958e-02),
    11: (-1.21904997, -8.444401e-01, 8.3874775e-01, -1.4624103e-01, -1.5695458e-01, 9.9313878e-02, -1.3656695e-01, 1.3215346e-01, -2.6240858e-02, -2.0517831e-02, 4.5039847e-03, 5.0654286e-03, -2.3824603e-03, 2.9979663e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285565B2/example-10")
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

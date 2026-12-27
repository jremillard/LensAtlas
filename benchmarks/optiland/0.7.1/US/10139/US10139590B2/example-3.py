"""US10139590B2/example-3: miniature camera lens, 6 elements, 6.553 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.553 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-22.12956, 0.85, (1.58913, 61.13)),  # 1
    (6.40035, 1.926, None),
    (INF, 3.5, (1.53156, 55.12)),
    (-8.90648, 1.692, None),
    (INF, 1.198, None),  # 5: stop
    (11.61137, 3.608, (1.755, 52.32)),
    (-11.61137, 0.218, None),
    (8.67631, 1.233, (1.6336, 23.61)),
    (3.21958, 0.604, None),
    (8.71262, 3.553, (1.53156, 55.12)),  # 10
    (-8.11928, 1.004, None),
    (10.24151, 1.364, (1.6336, 23.61)),
    (5.85914, 0.5, None),
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 2.758, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, 0.0, -8.9415823e-05, -1.1899567e-03, 7.5867201e-04, -1.2440016e-04, -7.5017724e-05, 3.3451978e-05, 6.7400099e-07, -2.3554763e-06, 1.996853e-07, 7.5506858e-08, -1.0005595e-08, -9.6733561e-10, 1.5431821e-10),
    4: (-5.8397263, 0.0, -1.7595448e-03, 5.6879141e-05, 9.1014461e-05, 3.393291e-05, -5.9785901e-05, 1.4400936e-05, 5.1804866e-06, -2.4096661e-06, -2.8857288e-08, 1.2385918e-07, -9.8748503e-09, -2.1511649e-09, 2.6500947e-10),
    8: (-4.1893572, 3.6630158e-18, -7.5961223e-03, -2.740842e-03, 2.1547244e-03, -1.2252576e-04, -2.4732791e-04, 6.2161237e-05, 1.1756743e-05, -5.7168309e-06, -5.3633077e-08, 2.2355335e-07, -1.3009688e-08, -3.2362282e-09, 2.8807541e-10),
    9: (-0.69130156, 0.0, -1.4245494e-02, -3.0731848e-03, 2.990161e-03, 1.7319604e-04, -5.3567575e-04, 5.5252227e-05, 5.3562217e-05, -1.0141166e-05, -2.548129e-06, 6.2204377e-07, 4.1580193e-08, -1.3487842e-08, 2.6908878e-10),
    10: (-0.02598061, 1.5235972e-18, -1.6415276e-03, -5.1986844e-05, 2.5088287e-04, -4.1604935e-05, -3.4581812e-05, 1.7246167e-05, 2.5793701e-06, -1.6048242e-06, -8.4611105e-08, 5.6628161e-08, 1.5623939e-09, -7.1881127e-10, -1.3754231e-11),
    11: (-5.8151219, 0.0, -5.3590675e-03, -3.2110885e-04, 1.214335e-03, -2.6156231e-05, -1.4871945e-04, 1.7611405e-05, 8.6336807e-06, -1.7308312e-06, -1.7316458e-07, 6.5898206e-08, -2.1796051e-09, -8.9344392e-10, 8.7178055e-11),
    12: (-0.33042077, 0.0, -1.2830959e-02, -1.6423578e-03, 9.100059e-04, 1.49649e-03, -8.6666426e-04, -8.7432387e-05, 1.9856547e-04, -4.208126e-05, -1.3069998e-05, 5.9947844e-06, -1.292057e-07, -2.2374688e-07, 2.6766886e-08),
    13: (-1.8180864, 8.8004679e-18, -9.4965283e-03, -2.5705618e-03, 1.9738101e-03, 1.8556376e-04, -2.2605189e-04, -6.3315176e-06, 1.4153924e-05, 6.4049107e-07, -6.145297e-07, -1.8852403e-08, 1.3156812e-08, 2.2139883e-10, -1.0689213e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139590B2/example-3")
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

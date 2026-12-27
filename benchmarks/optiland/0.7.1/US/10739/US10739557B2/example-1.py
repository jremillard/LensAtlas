"""US10739557B2/example-1: camera lens, 9 elements, 18.501 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 18.501 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.49536, 1.196, (1.48749, 70.24)),  # 1
    (7.47068, 9.592, None),
    (132.64967, 3.267, (1.883, 40.76)),
    (-8.7426, 0.896, (1.6668, 33.05)),
    (-83.60663, 1.194, None),  # 5
    (INF, 1.4, None),  # 6: stop
    (11.7414, 2.9, (1.7725, 49.6)),
    (6.96123, 3.436, (1.497, 81.61)),
    (-100.32361, 0.499, None),
    (-18.66232, 2.286, (1.58313, 59.38)),  # 10
    (-11.28556, 2.393, None),
    (-6.24991, 1.548, (1.8061, 40.73)),
    (-10.50784, 3.158, None),
    (-1495.57928, 0.999, (1.89286, 20.36)),
    (72.79315, 4.97, (1.48749, 70.24)),  # 15
    (-16.80658, 10.0, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 2.593, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, 4.7673684e-04, -1.4458765e-04, 2.3455783e-04, -7.9871867e-05, -5.7626974e-05, 1.3977004e-04, -1.530404e-04, 1.1221689e-04, -6.1421251e-05, 2.646835e-05, -9.073564e-06, 2.4374771e-06, -5.0218636e-07, 7.7599056e-08, -8.7312695e-09, 6.788696e-10, -3.2721529e-11, 7.3673275e-13),
    11: (-1.0, 1.2073552e-04, 4.9325509e-04, -2.7510162e-04, 2.5263317e-04, -2.5731689e-04, 2.6151934e-04, -2.2753489e-04, 1.5501455e-04, -8.1558324e-05, 3.3358109e-05, -1.0655138e-05, 2.6505243e-06, -5.0790474e-07, 7.3458215e-08, -7.7486566e-09, 5.6208317e-10, -2.5050335e-11, 5.1677388e-13),
    12: (-1.0, 1.5344417e-03, 5.6463e-04, 4.4267606e-04, 2.254978e-04, -5.3003708e-04, 5.2119294e-04, -4.0305249e-04, 2.5356067e-04, -1.2569026e-04, 4.8485442e-05, -1.4562763e-05, 3.4021844e-06, -6.1250365e-07, 8.3271176e-08, -8.2567388e-09, 5.6280803e-10, -2.3564987e-11, 4.5686362e-13),
    13: (-1.0, 1.9418523e-03, -4.6478728e-04, 9.2661157e-04, -9.1963541e-05, -2.4289451e-04, 2.5310387e-04, -1.7874464e-04, 1.0173268e-04, -4.6118613e-05, 1.6375258e-05, -4.5341765e-06, 9.7588818e-07, -1.616998e-07, 2.0224158e-08, -1.8453215e-09, 1.1582217e-10, -4.4683001e-12, 7.9845279e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739557B2/example-1")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))

"""US9739978B2/example-6: miniature camera lens, 6 elements, 4.48 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.48 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14946, None),  # 1: stop
    (2.02245, 0.7501, (1.54488, 54.867)),
    (-52.10802, 0.0642, None),
    (5.89422, 0.23559, (1.6335, 24.6)),
    (2.36956, 0.54524, None),  # 5
    (14.09037, 0.38424, (1.54488, 54.867)),
    (12.08155, 0.52746, None),
    (-41.66599, 0.55299, (1.54488, 54.867)),
    (-1.65911, 0.08626, None),
    (-4.11417, 0.30396, (1.6335, 24.6)),  # 10
    (-3.778, 0.30655, None),
    (-100.00057, 0.5016, (1.54488, 54.867)),
    (1.4663, 0.47831, None),
    (INF, 0.25111, (1.51633, 64.141)),
    (INF, 0.51276, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A13
    2: (0.0911264, -6.642454e-02, 3.7252251e-01, -7.0487176e-01, -1.1777617e+00, 8.0280017e+00, -1.6560746e+01, 1.7921874e+01, -1.0665016e+01, 3.1602968e+00, -3.2797393e-01),
    3: (-682.30459, -2.7405631e-01, 1.2161412e+00, -6.6565026e+00, 2.5856839e+01, -6.1304302e+01, 9.2089456e+01, -8.941634e+01, 5.4670145e+01, -1.9189536e+01, 2.9557563e+00),
    4: (-50.186932, -3.5324233e-01, 1.6922199e+00, -1.0197537e+01, 3.9424741e+01, -8.8268816e+01, 1.2140583e+02, -1.0483861e+02, 5.5212365e+01, -1.6052686e+01, 1.9467874e+00),
    5: (-8.2909569, -6.2486184e-02, -5.7163635e-01, 5.1296137e+00, -2.0901677e+01, 5.456025e+01, -9.2348839e+01, 9.9978999e+01, -6.676998e+01, 2.5057606e+01, -4.0386306e+00),
    6: (75.305076, -3.625706e-01, 3.0322742e+00, -2.0928836e+01, 8.2758339e+01, -2.042384e+02, 3.265743e+02, -3.3933753e+02, 2.2164448e+02, -8.2837655e+01, 1.3537819e+01),
    7: (-41.894661, -1.7685186e-01, 9.1178715e-01, -6.5463808e+00, 2.4950103e+01, -5.7695772e+01, 8.5398283e+01, -8.1715261e+01, 4.9029256e+01, -1.6806144e+01, 2.5157615e+00),
    8: (-13.69041, -1.539867e-01, 1.1417864e+00, -3.9784964e+00, 7.8559543e+00, -9.5760649e+00, 7.4174364e+00, -3.6176509e+00, 1.0535738e+00, -1.6104073e-01, 9.0201165e-03),
    9: (-0.611378, -6.9345814e-02, 1.1450636e-01, 6.2087492e-01, -1.9880747e+00, 2.7850516e+00, -2.2723448e+00, 1.2003565e+00, -4.3122827e-01, 9.899887e-02, -1.0748008e-02),
    10: (-3.8032853, -9.0546699e-02, 3.5746768e-01, -5.6837764e-01, 5.5977945e-01, -5.154558e-01, 4.5267784e-01, -2.7761149e-01, 1.0072908e-01, -1.9412368e-02, 1.5356484e-03),
    11: (-1.033828042, 9.599579e-02, -1.1630574e-01, 2.3899325e-01, -4.7842693e-01, 4.4397137e-01, -1.8371428e-01, 1.9660316e-02, 9.5273869e-03, -3.261762e-03, 3.0193945e-04),
    12: (5.7017818, -1.2203361e-01, -8.0343777e-02, 3.2625256e-01, -3.8679489e-01, 2.6640072e-01, -1.1112213e-01, 2.8253378e-02, -4.5216179e-03, 4.8435118e-04, -3.0250784e-05),
    13: (-6.1367325, -1.4940508e-01, 1.7846543e-01, -1.8195125e-01, 1.6864689e-01, -1.0688787e-01, 4.0365043e-02, -7.961566e-03, 3.9093011e-04, 1.2156146e-04, -1.6097231e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9739978B2/example-6")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))

"""US9323029B2/example-3: miniature camera lens, 6 elements, 5.11 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.11 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16227, None),  # 1: stop
    (2.4443, 0.77148, (1.54488, 54.867)),
    (-138.24696, 0.04087, None),
    (6.48168, 0.29093, (1.6335, 23.618)),
    (3.27204, 0.61343, None),  # 5
    (14.52377, 0.4572, (1.54488, 54.867)),
    (25.0345, 0.38017, None),
    (49.94993, 0.41504, (1.54488, 54.867)),
    (-2.23032, 0.10829, None),
    (-1.41785, 0.47628, (1.6335, 23.618)),  # 10
    (-1.66227, 0.51472, None),
    (-30.80746, 0.86227, (1.54488, 54.867)),
    (1.91322, 0.5193, None),
    (INF, 0.27263, (1.51633, 64.141)),
    (INF, 0.47063, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    2: (0.3095166, -1.1445914e-02, -9.089362e-03, 5.2031825e-02, -1.1645246e-01, -2.4893377e-02, 9.237494e-01, -2.6152176e+00, 3.5867729e+00, -2.6761401e+00, 1.0405588e+00, -1.6556463e-01),
    3: (8.0720329, -1.9460569e-01, 1.0364465e-01, -7.7562176e-01, 5.0148286e+00, -1.0624073e+01, 9.7710629e+00, -1.4606834e+00, -5.3434187e+00, 5.2397236e+00, -2.1066102e+00, 3.3017604e-01),
    4: (-22.341937, -2.5516515e-01, 7.0669646e-02, 4.878583e-01, -1.4029639e-01, -5.0472243e-01, 2.5577237e-01, 9.9701954e-02, -1.8144934e-01, 3.6572833e-01, -3.4037982e-01, 1.0138921e-01),
    5: (-8.1610948, -7.392548e-02, 4.2581379e-02, 1.0235062e-01, -4.5127772e-02, -1.5782182e-02, -5.9110644e-02, 3.1892154e-02, 6.587922e-02, -6.4420099e-02, 1.7819058e-02, -9.3092877e-04),
    6: (7.4260955, -1.1055149e-01, 1.1422504e-01, 1.1352538e-01, -1.1474924e+00, 2.473389e+00, -1.8225982e+00, -1.4397291e+00, 3.9238431e+00, -3.1875403e+00, 1.1939767e+00, -1.7415877e-01),
    7: (-4234.3103, -1.4144925e-01, 2.2024398e-01, -2.0968325e-02, -1.0821569e+00, 2.3986302e+00, -2.6144015e+00, 1.8798794e+00, -1.2240984e+00, 7.5883476e-01, -3.0900631e-01, 5.2855753e-02),
    8: (99.0, -1.2857377e-01, 1.1120002e-01, 9.0554812e-02, -5.7136476e-01, 6.4978122e-01, 4.3765206e-01, -2.0134634e+00, 2.4335836e+00, -1.4977289e+00, 4.7668929e-01, -6.2439659e-02),
    9: (0.5164298, -1.5944515e-01, 3.678276e-01, 6.2274659e-01, -2.7275143e+00, 4.163362e+00, -3.5477703e+00, 9.9728208e-01, 1.276495e+00, -1.4661887e+00, 5.9023505e-01, -8.6266989e-02),
    10: (-4.0157435, -1.0790011e-01, 4.352171e-01, -6.867591e-02, -6.1207352e-01, 4.9680267e-01, -2.1054857e-01, 1.6618335e-01, 4.0272055e-03, -1.3667776e-01, 8.1611555e-02, -1.4440192e-02),
    11: (-0.89990244, 1.2252748e-01, 6.4823974e-02, -9.5332951e-02, -4.1159424e-02, 3.9387768e-02, 1.1003405e-02, -6.3320667e-03, -4.1363712e-03, 2.4326495e-03, -3.4311049e-04, 4.0233836e-06),
    12: (9.689633, -6.6928201e-02, 1.7136427e-02, 4.2304823e-03, -6.9458108e-03, 3.0775483e-03, 1.368571e-04, 2.513156e-04, -3.5194227e-04, 7.8000979e-05, 1.8816008e-07, -9.4473991e-07),
    13: (-6.8744527, -5.9784711e-02, 3.8685101e-02, -1.1224341e-02, 9.3787113e-04, 2.5428008e-04, -7.3472598e-05, 1.3761492e-05, -7.4311672e-06, 2.3897572e-06, -3.4821243e-07, 1.962553e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323029B2/example-3")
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

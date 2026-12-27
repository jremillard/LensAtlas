"""US9423594B2/example-6: miniature camera lens, 6 elements, 2.87 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.87 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.1978, 0.33, (1.53385, 53.84)),  # 1
    (-3.1547, 0.11, None),
    (INF, 0.0, None),  # 3: stop
    (2.7921, 0.99, (1.53385, 53.84)),
    (-0.9454, 0.08, None),  # 5
    (-1.57, 0.3, (1.63351, 23.63)),
    (-19.4407, 0.69, None),
    (-0.6378, 0.41, (1.53385, 53.84)),
    (-1.0182, 0.07, None),
    (3.6516, 0.43, (1.53385, 53.84)),  # 10
    (-15.1938, 0.09, None),
    (1.5656, 0.66, (1.53385, 53.84)),
    (1.4105, 0.4, None),
    (INF, 0.15, (1.51633, 64.14)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-1.65422394, 4.187878e-03, 3.0795604e-03, -2.1210838e-03, -2.0065687e-03, -2.4319703e-03, -1.1465344e-02, 5.3078062e-02, -2.8676558e-02),
    2: (-1.99999103, 1.901442e-03, -3.7325999e-03, -5.9240945e-03, -6.082084e-03, -5.4265593e-02, 1.2939429e-01, 2.6579052e-01, -3.3729435e-01),
    4: (-24.178071, -2.2030522e-02, 2.3742123e-01, -5.1449577e-01, 4.346016e-01, -1.1553661e-01, -4.9400522e-01, 5.9947227e-01, -1.758946e-01),
    5: (-0.38384146, 1.95796e-01, -3.4691883e-02, 1.1940124e-01, -2.288377e-01, -1.0207889e-01, 6.5027237e-02, -1.0508358e-01, 2.6602797e-01),
    6: (-6.5561305, 1.6009172e-01, -1.9472849e-01, 8.8301735e-02, -3.2352834e-01, -1.4110103e-01, 2.6202308e-01, -2.3630906e-02, 1.0477994e-01),
    7: (-11.000043, 3.5032035e-02, -9.2419943e-02, 4.3132188e-01, -9.946864e-01, 8.6529745e-01, -2.4673668e-01, -2.8423758e-02, 5.4052003e-03),
    8: (-1.52679461, -2.5823448e-01, 1.1209691e+00, -3.1315995e+00, 5.0958125e+00, -4.2062939e+00, 1.2417172e+00, 4.5784227e-01, -2.8912667e-01),
    9: (-1.38009873, -2.7095483e-01, 7.9888559e-01, -1.7678664e+00, 1.9873286e+00, -9.784362e-01, -6.9728809e-02, 2.7042538e-01, -6.3331159e-02),
    10: (-0.09770681, 6.515349e-02, -5.274058e-02, -1.2613054e-02, -1.1815205e-03, 6.2734043e-04, 7.3093448e-04, 1.899215e-04, -7.6497789e-04),
    11: (-0.03048648, 7.4557647e-02, -3.5421555e-03, -6.8401189e-03, -3.0351447e-03, -1.1341709e-03, -3.7089672e-04, 3.8087964e-05, 2.3736216e-04),
    12: (-3.2523553, 1.0017989e-01, -5.3436981e-01, 4.7260562e-01, -1.39708e-01, -4.1051194e-02, 4.2399746e-02, -1.1326066e-02, 1.0312424e-03),
    13: (-9.2142571, 1.4107604e-01, -2.4696283e-01, 1.1846423e-01, 2.9981791e-02, -6.0210235e-02, 2.7558842e-02, -5.6004003e-03, 4.2432141e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423594B2/example-6")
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

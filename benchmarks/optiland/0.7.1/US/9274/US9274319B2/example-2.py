"""US9274319B2/example-2: miniature camera lens, 5 elements, 3.66 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.221, None),  # 1: stop
    (1.48711, 0.576, (1.54488, 54.87)),
    (-48.69923, 0.09, None),
    (-2.59267, 0.258, (1.6335, 23.62)),
    (-11.74413, 0.144, None),  # 5
    (2.69604, 0.256, (1.6335, 23.62)),
    (2.63066, 0.483, None),
    (-3.37527, 0.71, (1.54488, 54.87)),
    (-1.07355, 0.414, None),
    (65.7819, 0.261, (1.54488, 54.87)),  # 10
    (1.23284, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.562, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-2.4088685, 6.8322612e-02, -5.3240416e-01, 4.6053536e+00, -1.535135e+01, 2.2267411e+01, -9.8051395e+00, 5.9443522e+00, -5.6621313e+01, 1.1230858e+02, -8.6384485e+01, 1.7341765e+01, 1.0198367e+01, -4.0841693e+00),
    3: (-8.7480709, -3.4870417e-01, 3.05717e+00, -1.5166393e+01, 4.5362648e+01, -7.4108755e+01, -1.5795975e+00, 2.886121e+02, -6.0063409e+02, 4.8953907e+02, 5.2288012e+01, -4.1149106e+02, 2.9629176e+02, -7.1936083e+01),
    4: (-29.757546, -8.1078728e-02, 1.5975657e+00, -7.6273157e+00, 2.289187e+01, -4.7993237e+01, 6.2211437e+01, -6.6383894e+00, -1.3020378e+02, 1.8272082e+02, -6.91354e+00, -1.9502241e+02, 1.7481367e+02, -4.9613923e+01),
    5: (-2.9425292, -7.8675452e-02, 3.4850945e+00, -2.0997923e+01, 7.5979423e+01, -1.7161782e+02, 2.1243348e+02, -6.4125109e+01, -2.6839518e+01, -6.385447e+02, 1.9894397e+03, -2.554223e+03, 1.5965718e+03, -4.0174613e+02),
    6: (-4.9293239, -5.0613466e-01, 2.3139225e+00, -8.3239934e+00, 2.4503298e+01, -8.8831607e+01, 2.4721086e+02, -3.2514548e+02, -3.1054662e+01, 5.1332574e+02, -2.0141515e+02, -6.3904776e+02, 7.6292601e+02, -2.5665569e+02),
    7: (-1.19602572, -3.2821284e-02, -4.8828018e-01, 7.9968368e-01, -2.1841829e-02, -9.0057662e-01, -1.6879037e+00, 4.117868e+00, 5.2849658e+00, -1.8834899e+01, 1.4384166e+01, 1.7302255e+00, -6.7262874e+00, 2.2783547e+00),
    8: (-1.38745971, -8.8598471e-02, 1.1310818e+00, -2.0860026e+00, -1.7284114e+01, 9.6099662e+01, -2.0106409e+02, 1.8351386e+02, -1.9439067e+01, -6.1938964e+01, -3.9601069e+01, 1.2230152e+02, -7.8517137e+01, 1.6944873e+01),
    9: (-0.67493397, 6.4224152e-01, -4.4916262e+00, 2.1136598e+01, -5.6744098e+01, 8.4703239e+01, -5.6909364e+01, -1.5406461e+01, 5.1768567e+01, -2.1176786e+01, -1.8042773e+01, 2.2251784e+01, -8.9474275e+00, 1.3226049e+00),
    10: (0.5510672, -2.6976787e-01, 1.2241351e-01, -1.3578743e-01, 6.2516346e-01, -8.7472325e-01, 5.425031e-01, -1.6031006e-01, 1.3232722e-02, 6.0436664e-03, 1.4854825e-02, -2.2818661e-02, 1.0572152e-02, -1.6382448e-03),
    11: (-1.17430779, -7.4487498e-01, 8.2529406e-01, -3.8404107e-01, 6.570047e-02, 8.5778834e-02, -2.0286287e-01, 1.7823424e-01, -5.0739758e-02, -2.0445611e-02, 1.8662435e-02, -4.8058229e-03, 3.5744103e-04, 2.0389794e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-2")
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

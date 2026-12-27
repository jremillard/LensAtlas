"""US9400372B2/example-1: miniature camera lens, 5 elements, 3.728 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.728 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 3.728, None),  # 1: stop
    (1.42404, 0.628, (1.54488, 54.87)),
    (-10.84071, 0.101, None),
    (-2.34452, 0.25, (1.6335, 23.62)),
    (-16.42257, 0.267, None),  # 5
    (5.88404, 0.25, (1.6335, 23.62)),
    (8.19485, 0.378, None),
    (-1.99781, 0.572, (1.54488, 54.87)),
    (-1.17793, 0.497, None),
    (8.14725, 0.36, (1.54488, 54.87)),  # 10
    (1.3287, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.409, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-1.025170823, -2.9858617e+00, 5.7987329e+01, -4.6757139e+02, 2.0425809e+03, -5.2066693e+03, 7.6033393e+03, -5.4282891e+03, 1.1169928e+03, -2.8937747e+03, 1.0115916e+04, -1.2104317e+04, 6.5417212e+03, -1.3749691e+03),
    3: (1.7648309, -1.015545e+00, 2.0076911e+01, -1.5536528e+02, 6.4067704e+02, -1.456472e+03, 1.5155981e+03, 4.3138523e+02, -2.6121465e+03, 1.169102e+03, 3.1027749e+03, -4.8329815e+03, 2.7749523e+03, -5.9663248e+02),
    4: (-4.6056066, 2.8824816e-01, 1.3404005e+00, -5.4859706e+00, 4.9737186e+00, 3.9894603e+00, 9.0238827e+00, -6.1880969e+01, 7.1861642e+01, 1.7330914e+00, -1.5942659e+01, -6.9652134e+01, 9.1276352e+01, -3.1328407e+01),
    5: (-10.9999986, 3.5531213e-01, 2.3579061e-01, -2.0368338e+00, 3.621333e+00, -1.9767944e+00, -4.625646e+00, 7.6843995e+00, 6.9185498e+00, -1.5075702e+01, -2.4545297e+01, 7.1736418e+01, -5.8697668e+01, 1.6620445e+01),
    6: (4.3333697, -3.7467509e-03, -9.2030341e-02, -1.3166643e+00, 2.5058495e+00, 3.7925525e+00, -1.8360908e+01, 2.1764146e+01, -1.5981394e+01, 2.5986162e+01, -1.3657259e+01, -4.6222883e+01, 6.8110015e+01, -2.6881712e+01),
    7: (8.9987158, -1.3759376e-01, 3.816461e-01, 6.7200434e-01, -6.6937802e+00, 1.5001232e+01, -2.0766593e+01, 2.4021999e+01, -9.85613e+00, -3.2003888e+01, 5.4278462e+01, -2.4885859e+01, -4.696586e+00, 4.6136396e+00),
    8: (-0.6451308, -1.3934698e-01, 1.6181464e-02, 9.6779201e+00, -5.6184751e+01, 1.5470895e+02, -2.3500067e+02, 1.7165267e+02, 5.6261232e+00, -7.5149715e+01, -3.6554635e+01, 1.2838651e+02, -8.6828181e+01, 1.9794498e+01),
    9: (-1.25650089, 1.0315139e-02, 2.0182278e+00, -1.379377e+01, 4.4820613e+01, -8.1479963e+01, 8.1010063e+01, -3.0543779e+01, -1.6319922e+01, 1.5730489e+01, 5.8224813e+00, -1.153911e+01, 5.0672211e+00, -7.6369467e-01),
    10: (7.1761596, -3.2831131e-01, 9.2489318e-02, 5.2209488e-02, 3.9015293e-01, -6.2843586e-01, 2.2001147e-01, 1.2795123e-01, -9.9011195e-02, -4.2837916e-03, 3.0504564e-02, -1.8047133e-02, 5.2690366e-03, -6.2901349e-04),
    11: (-1.37525122, -5.7096805e-01, 2.784974e-01, 7.3054159e-01, -1.2919965e+00, 7.9482645e-01, 8.4258087e-02, -4.3272944e-01, 2.2177576e-01, 2.214355e-02, -6.9548878e-02, 3.1132875e-02, -6.1938965e-03, 4.8191846e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9400372B2/example-1")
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

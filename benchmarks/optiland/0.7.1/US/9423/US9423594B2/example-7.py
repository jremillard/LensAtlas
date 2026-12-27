"""US9423594B2/example-7: miniature camera lens, 6 elements, 2.88 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.8157, 0.33, (1.53385, 53.84)),  # 1
    (-2.4241, 0.09, None),
    (INF, 0.0, None),  # 3: stop
    (2.7203, 0.99, (1.53385, 53.84)),
    (-0.9693, 0.08, None),  # 5
    (-1.5695, 0.3, (1.63351, 23.63)),
    (-27.725, 0.76, None),
    (-0.6472, 0.41, (1.53385, 53.84)),
    (-1.0462, 0.07, None),
    (3.3686, 0.61, (1.53385, 53.84)),  # 10
    (-13.8096, 0.07, None),
    (1.4192, 0.58, (1.53385, 53.84)),
    (1.3209, 0.4, None),
    (INF, 0.15, (1.51633, 64.14)),
    (INF, 0.45, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-1.91950145, 4.5148805e-03, 3.0878642e-03, -3.8539675e-03, -4.9568548e-03, -2.6744018e-03, 1.8384508e-05, 6.5743136e-02, -5.0531502e-02),
    2: (-2.0, 1.7492954e-03, -4.0879017e-03, -3.7458501e-03, 2.0858978e-03, -3.8022634e-02, 2.2907132e-02, 3.7205184e-01, -3.5536441e-01),
    4: (-24.17316, -1.9222202e-02, 2.3672031e-01, -5.1351827e-01, 4.3535406e-01, -1.1535211e-01, -4.9764232e-01, 5.9306138e-01, -1.6448073e-01),
    5: (-0.32247357, 1.9390519e-01, -3.2853837e-02, 1.1944524e-01, -2.2853617e-01, -1.0105417e-01, 6.6418135e-02, -1.0450928e-01, 2.634374e-01),
    6: (-6.7577507, 1.6864291e-01, -1.9500827e-01, 8.8500924e-02, -3.2336383e-01, -1.4111126e-01, 2.6177395e-01, -2.4186981e-02, 1.0378299e-01),
    7: (3.1143223, 4.6453957e-02, -9.7048662e-02, 4.3030946e-01, -9.9505504e-01, 8.6497288e-01, -2.47033e-01, -2.8585175e-02, 5.5172454e-03),
    8: (-1.23746056, -2.3829392e-01, 1.1251697e+00, -3.1311031e+00, 5.095842e+00, -4.2062336e+00, 1.2418307e+00, 4.5796597e-01, -2.8903431e-01),
    9: (-1.24027787, -2.8574129e-01, 7.9745375e-01, -1.7678354e+00, 1.9873616e+00, -9.7843175e-01, -6.9747598e-02, 2.7039512e-01, -6.3359407e-02),
    10: (-0.16940729, 5.427026e-02, -5.2501879e-02, -1.285229e-02, -1.1975521e-03, 6.4641466e-04, 7.406034e-04, 1.801052e-04, -7.8353492e-04),
    11: (-0.0000000199999999895, 8.0169198e-02, -1.400894e-02, -7.1166398e-03, -3.0805557e-03, -1.1403931e-03, -3.7836265e-04, 3.9011448e-05, 2.3738621e-04),
    12: (-2.5720318, 7.217535e-02, -5.3217742e-01, 4.728088e-01, -1.3967309e-01, -4.1042229e-02, 4.2402542e-02, -1.1325079e-02, 1.0315642e-03),
    13: (-9.5729277, 1.36977e-01, -2.5348447e-01, 1.1921225e-01, 3.0095989e-02, -6.0135151e-02, 2.7567962e-02, -5.6010657e-03, 4.230439e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423594B2/example-7")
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

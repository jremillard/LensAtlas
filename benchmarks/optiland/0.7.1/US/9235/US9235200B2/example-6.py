"""US9235200B2/example-6: miniature camera lens, 6 elements, 2.576 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.576 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.58688, 0.25, (1.63351, 23.63)),  # 1
    (1.32726, 0.367, None),
    (INF, -0.03, None),  # 3: stop
    (2.43954, 0.5, (1.54492, 55.89)),
    (-2.14381, 0.315, None),  # 5
    (-2.27435, 0.22, (1.63351, 23.63)),
    (51.26493, 0.121, None),
    (-3.84835, 0.416, (1.54492, 55.89)),
    (-24.28973, 0.08, None),
    (7.72321, 0.615, (1.54492, 55.89)),  # 10
    (-1.02648, 0.08, None),
    (0.94682, 0.351, (1.54492, 55.89)),
    (0.5228, 0.527, None),
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.416, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-1.20681301, 1.2238489e-02, -2.9914007e-02, 5.42669e-01, -1.0199425e+00, 2.7579081e-01, 1.5533398e+00, -2.0090119e+00, 5.7420428e-01),
    2: (-10.6128865, 6.330017e-02, 2.2999473e-01, 1.7705378e+00, -2.4029223e+00, -1.0527443e+01, 3.7353845e+01, -4.4224487e+01, 1.8424894e+01),
    4: (-5.8288637, -1.6575348e-02, 2.8715381e-01, -9.9202486e-01, 2.1259734e+00, -4.1838918e-01, -5.2063938e+00, 7.7224974e+00, -3.5467311e+00),
    5: (-12.087637, 8.4790249e-03, -3.0454663e-01, -7.8819849e-02, 5.6846878e-01, -2.4902781e-01, -1.2272922e+00, 2.1201359e+00, -1.1857967e+00),
    6: (-15.100718, -1.4321899e-02, -8.9790566e-01, 1.5096196e+00, -2.9790469e+00, 7.6542658e-01, 9.8005017e+00, -1.5407844e+01, 6.675199e+00),
    7: (48.999998, 9.1706117e-02, -1.2824542e+00, 2.6951911e+00, -2.7064145e+00, 1.2189171e+00, -4.5102984e-01, 6.447277e-01, -4.035238e-01),
    8: (2.4991812, 3.41616e-02, -3.9588189e-01, -6.8834784e-01, 5.968383e+00, -8.7533097e+00, 2.3613819e+00, 3.2572425e+00, -1.7851079e+00),
    9: (-51.000009, -3.0771303e-01, 8.7915066e-02, -1.451068e+00, 3.5695438e+00, -1.8274358e+00, -7.704106e-01, -1.071773e-01, 5.6236861e-01),
    10: (-43.963409, -1.8915574e-01, -1.1051689e-01, -7.7910213e-02, 5.6509147e-01, -2.6733544e-02, -3.6448885e-01, -1.6167794e-01, 2.1063395e-01),
    11: (-1.99592669, -3.0733457e-01, 1.0658757e+00, -1.2777595e+00, 2.7732551e-01, 3.3217286e-01, -1.860301e-02, -1.1350534e-01, 3.0113158e-02),
    12: (-1.67073619, -2.120273e-01, -3.3597674e-01, -1.0016037e-01, 5.2260376e-01, -3.7782976e-01, 1.4173604e-01, -3.2888288e-02, 4.0372371e-03),
    13: (-2.9903981, 1.4313275e-01, -7.8079108e-01, 7.5062828e-01, -2.4072408e-01, -6.3675361e-02, 6.6408247e-02, -1.6239569e-02, 1.1258179e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235200B2/example-6")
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

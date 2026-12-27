"""US9423594B2/example-3: miniature camera lens, 6 elements, 3.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.02 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.7166, 0.67, (1.53385, 53.84)),  # 1
    (-3.8349, 0.07, None),
    (INF, 0.0, None),  # 3: stop
    (2.621, 0.97, (1.53385, 53.84)),
    (-1.125, 0.08, None),  # 5
    (-1.8767, 0.3, (1.629, 19.8)),
    (60.9157, 0.8, None),
    (-0.6715, 0.41, (1.548, 53.84)),
    (-0.8685, 0.07, None),
    (3.9769, 0.77, (1.551, 53.84)),  # 10
    (-2.073, 0.07, None),
    (19.5821, 0.34, (1.53385, 53.84)),
    (1.3605, 0.25, None),
    (INF, 0.15, (1.51633, 64.14)),
    (INF, 0.69, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    4: (-20.957556, -2.5920047e-02, 2.9773687e-01, -5.2221891e-01, 4.0748379e-01, -1.4469672e-01, -4.2420742e-01, 7.2663949e-01, -4.1414775e-01),
    5: (-0.11915796, 1.4778214e-01, -4.1053978e-02, 1.188935e-01, -2.3017887e-01, -1.0311942e-01, 6.6425172e-02, -9.8045218e-02, 3.0328775e-01),
    6: (-9.8495222, 1.1450731e-01, -2.0305869e-01, 8.276191e-02, -3.3764154e-01, -1.4615697e-01, 2.8528572e-01, 1.5189444e-02, 1.4207717e-01),
    7: (9.000009, 1.6349517e-02, -1.0608103e-01, 4.3811531e-01, -1.0207237e+00, 8.9224466e-01, -2.5407548e-01, -2.748198e-02, 2.4295101e-03),
    8: (-0.910377399, -1.3242345e-01, 1.14583e+00, -3.1230376e+00, 5.0980481e+00, -4.2054716e+00, 1.2415609e+00, 4.5559823e-01, -3.051039e-01),
    9: (-1.27280858, -2.1084972e-01, 7.8566219e-01, -1.7710866e+00, 1.9872777e+00, -9.7855045e-01, -7.007145e-02, 2.7013562e-01, -6.3755146e-02),
    10: (-1.99998383, -1.7691266e-02, -4.92163e-02, -7.2062381e-03, -1.9652959e-04, 4.6079767e-04, 4.1537979e-04, -1.5381646e-04, -6.8841506e-04),
    11: (-0.21703589, 4.8523491e-02, 3.4897568e-03, -3.4960944e-03, -2.0125115e-03, -6.9125878e-04, -1.2223763e-04, 1.2660387e-04, 2.3719937e-04),
    12: (-4.7941761, 6.0588634e-02, -5.1918587e-01, 4.7604195e-01, -1.3930436e-01, -4.1251541e-02, 4.2339494e-02, -1.1335971e-02, 1.0358088e-03),
    13: (-10.1748545, 9.1833095e-02, -2.3649565e-01, 1.2043924e-01, 3.1305309e-02, -6.0457937e-02, 2.7311969e-02, -5.6731053e-03, 4.5802899e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423594B2/example-3")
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

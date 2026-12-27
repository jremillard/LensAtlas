"""US9235029B2/example-1: miniature camera lens, 5 elements, 4.367 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.367 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 4.367, None),  # 1: stop
    (1.58994, 0.412, (1.5339, 55.95)),
    (10.91677, 0.1, None),
    (-7.55071, 0.349, (1.6332, 22)),
    (-20.94753, 0.6, None),  # 5
    (-4.16394, 0.493, (1.5338, 55.8)),
    (-4.1836, 0.506, None),
    (20.94741, 0.441, (1.6337, 23.7)),
    (-20.94753, 0.1, None),
    (9.56013, 1.017, (1.5338, 55.8)),  # 10
    (2.07517, 0.487, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.394, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A17
    2: (-21.197553, -2.9510637e-02, 9.661157e-01, -1.573092e+00, 1.1943657e+00, -1.7893743e+00, 6.8236503e+00, -1.0866183e+01, -6.8436225e+00, 4.7030947e+01, -4.9548162e+01, -2.2531192e+01, 7.7139454e+01, -3.0912496e+01, -3.8820784e+01, 4.2468422e+01),
    3: (-24.479016, -3.0225634e-02, 2.0961256e-01, -1.2891727e+00, 2.5969819e+00, -1.3282881e+00, -2.7816247e+00, 3.6666605e+00, 5.0524651e+00, -3.7898934e+01, 8.7522021e+01, -6.6543414e+01, -3.9322545e+01, 6.0173274e+01, 3.2259029e+01, -6.3117794e+01),
    4: (-17.806296, -3.9039137e-02, 1.921354e-01, -1.3508412e+00, 8.0616469e+00, -3.9675754e+01, 1.2593862e+02, -2.3505639e+02, 2.2945706e+02, -5.2572069e+01, -8.4509909e+01, -2.6080272e+01, 2.4956388e+02, -3.2385285e+02, 2.1680301e+02, -7.8600554e+01),
    5: (0.00000899999999993, 4.3782479e-02, -3.816437e-02, -1.7068379e+00, 1.1503519e+01, -3.2342947e+01, 4.1416439e+01, -1.5381973e+00, -5.2528365e+01, 1.1835389e+01, 1.1237551e+02, -1.3474351e+02, -6.0459613e+00, 1.2367767e+02, -9.8766846e+01, 2.8344015e+01),
    6: (-25.852523, -1.2182741e-02, -4.642568e-03, -5.5318142e-01, -2.7144082e-01, 4.7866473e+00, -7.9996572e+00, -8.2976059e-01, 1.3508711e+01, -8.075365e+00, -5.8106217e+00, 3.9388932e+00, 1.7658702e+00, 4.1933337e+00, -8.8144865e+00, 5.0853395e+00),
    7: (-10.8533211, 1.8157541e-02, -3.2361114e-01, 3.7057001e-01, -2.3488763e-01, -4.5179747e-01, 5.406954e-01, 5.7289226e-01, -8.1807402e-01, -2.8775394e-01, 7.6972584e-01, -3.3121303e-01, -6.6778308e-02, 1.4422193e-01, -4.8070072e-02, -1.0077295e-02),
    8: (-0.00069154, 1.3756403e-01, -6.7018041e-01, 2.4025932e+00, -5.9726073e+00, 1.0038132e+01, -1.3063663e+01, 1.3778315e+01, -1.225416e+01, 9.4197398e+00, -5.4699064e+00, 1.63468e+00, 7.3836421e-02, 1.6029368e-02, -2.4072519e-01, 1.3420231e-01),
    9: (0.7198259, 2.3336216e-01, 4.429228e-02, -4.3842794e-01, 3.1625362e-01, -4.7434984e-01, 7.7608183e-01, -5.282094e-01, 1.029737e-01, 5.5041402e-02, -4.7113672e-02, 1.3827338e-02, 2.0858623e-03, -5.4618365e-04, -1.6509934e-03, 7.987948e-04),
    10: (-7.2360277, 3.3852163e-01, -3.1788433e-01, -3.0644189e-01, 3.1012273e-01, 3.8099209e-02, -8.5542504e-02, -1.2920455e-02, 2.2928336e-02, 5.8175333e-03, -7.7556085e-03, 1.0922126e-04, 1.0757796e-03, -3.716117e-05, -1.5545326e-04, 4.3839237e-05),
    11: (-5.4784535, 1.4057931e-01, -4.3922311e-01, 6.9456892e-01, -8.6625712e-01, 6.918654e-01, -3.1208015e-01, 6.9672117e-02, -4.3303095e-03, -3.162081e-03, 2.8880576e-03, -9.6968859e-04, 6.7008595e-05, -4.0741827e-05, 4.4484475e-05, -1.2244325e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235029B2/example-1")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

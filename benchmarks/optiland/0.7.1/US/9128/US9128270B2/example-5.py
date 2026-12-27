"""US9128270B2/example-5: miniature camera lens, 7 elements, 4.212 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.212 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.249, None),  # 1: stop
    (2.4818, 0.287, (1.544884, 54.87)),
    (3.3918, 0.2, None),
    (2.8264, 0.498, (1.544884, 54.87)),
    (-16.2063, 0.081, None),  # 5
    (-4.5379, 0.068, (1.633506, 23.63)),
    (15.8277, 0.481, None),
    (6.9864, 0.618, (1.544884, 54.87)),
    (33.7741, 0.499, None),
    (7.6175, 0.611, (1.544884, 54.87)),  # 10
    (-4.2651, 0.449, None),
    (-3.4899, 0.19, (1.544884, 54.87)),
    (-1.8452, 0.439, None),
    (-1.7987, 0.383, (1.544884, 54.87)),
    (3.0918, 0.287, None),  # 15
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.435, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.363023345, -3.31345472e-02, 2.75518601e-01, -8.20921813e-01, 1.39351535e+00, -1.40471245e+00, 8.5163435e-01, -3.00392241e-01, 5.55854719e-02, -4.12697984e-03),
    3: (-0.886413611, -3.50805416e-03, 4.22231263e-03, 4.37491855e-04, -2.31481957e-05, -3.88474155e-04, -7.70721406e-05, -4.42622026e-05, -1.81012345e-05, -1.20921385e-04),
    4: (0.20363044, -1.44423656e-02, -1.26591771e-02, -5.6358108e-03, 5.4716471e-04, 1.21058842e-03, 4.301045e-04, -1.12990506e-04, -2.45757272e-04, -1.55055457e-04),
    5: (-2020.18382, -1.19053656e-01, 5.19779993e-01, -1.48547477e+00, 2.43731681e+00, -2.48878371e+00, 1.5985276e+00, -6.29996001e-01, 1.39669141e-01, -1.33253062e-02),
    6: (11.284176, 1.66142027e-01, -3.64400096e-01, 8.63558322e-01, -1.49039283e+00, 1.70086286e+00, -1.25050938e+00, 5.65517526e-01, -1.42223585e-01, 1.62991919e-02),
    7: (171.614226, 2.37723532e-01, -1.27230014e+00, 4.46319589e+00, -9.76822835e+00, 1.34352941e+01, -1.16421241e+01, 6.15522415e+00, -1.8116872e+00, 2.29456222e-01),
    8: (25.5460542, 3.38546394e-02, -6.87009109e-01, 2.23966975e+00, -4.46647719e+00, 5.55864187e+00, -4.36216037e+00, 2.09743335e+00, -5.64910883e-01, 6.60755744e-02),
    9: (350.623838, -6.94907201e-02, 9.68978624e-02, -4.94938538e-01, 1.08905813e+00, -1.42016621e+00, 1.14651385e+00, -5.63454481e-01, 1.5429626e-01, -1.7950923e-02),
    10: (-50.8065361, 1.97950357e-02, -5.44727595e-02, 1.0725298e-01, -1.48882818e-01, 1.13789613e-01, -5.34032699e-02, 1.52056665e-02, -2.43374872e-03, 1.74679086e-04),
    11: (1.65644518, 8.72196913e-03, 1.38346213e-02, -2.81954804e-02, 2.24419558e-02, -1.41274765e-02, 5.639612e-03, -1.34993277e-03, 1.87115259e-04, -1.07740737e-05),
    12: (-0.114086575, -3.09380694e-03, -4.5537281e-02, 4.4668882e-02, -3.53179175e-02, 1.90446451e-02, -6.35339978e-03, 1.2911027e-03, -1.48110909e-04, 7.2751456e-06),
    13: (-1.0568277183, 1.67306039e-01, -2.7939813e-01, 2.96069443e-01, -2.00023697e-01, 8.64184478e-02, -2.36487335e-02, 3.95855358e-03, -3.68455728e-04, 1.44962584e-05),
    14: (-0.544758271, 8.01454505e-02, -1.57096878e-01, 1.6789327e-01, -1.06718394e-01, 4.2894861e-02, -1.0865619e-02, 1.68255344e-03, -1.45493806e-04, 5.37842712e-06),
    15: (-2.37962822, -8.83614679e-02, 3.13190271e-02, -6.90794866e-03, 5.86170146e-05, 3.64212809e-04, -9.06997678e-05, 1.02704073e-05, -5.84588356e-07, 1.41810732e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9128270B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))

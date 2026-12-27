"""US9575290B2/example-5: miniature camera lens, 5 elements, 3.88 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.145, None),  # 1: stop
    (1.26282, 0.54, (1.54488, 54.87)),
    (12.50093, 0.087, None),
    (-5.40389, 0.238, (1.63351, 23.63)),
    (6.4388, 0.252, None),  # 5
    (2.83132, 0.246, (1.63351, 23.63)),
    (3.52017, 0.529, None),
    (-5.88598, 0.435, (1.63351, 23.63)),
    (-11.18131, 0.27, None),
    (1.5189, 0.565, (1.54488, 54.87)),  # 10
    (1.17723, 0.523, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.347, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A19
    2: (-1.27055718, -4.4601951e-02, 1.1376417e+00, -1.4178722e+01, 1.0188787e+02, -4.2449941e+02, 1.0451278e+03, -1.4225101e+03, 7.2578015e+02, 4.5866078e+02, -2.6442939e+02, -1.21654e+03, 1.7734352e+03, -9.4447084e+02, 1.8055449e+02, 0.0, 0.0, 0.0),
    3: (-5.1647829, 4.9244394e-04, -3.9974497e-01, 2.3937403e+00, -6.3453941e+00, -1.9495953e-01, 2.712883e+01, -6.2235174e+00, -6.7499972e+01, -1.45897e+02, 5.782379e+02, -1.3291897e+02, -1.1314946e+03, 1.3681651e+03, -4.8599375e+02, 0.0, 0.0, 0.0),
    4: (-10.2941894, -7.4659272e-03, 6.7687924e-02, -3.060109e+00, 2.5790525e+01, -9.7282591e+01, 1.77648e+02, -5.9259471e+01, -2.8864016e+02, 2.6289938e+02, 2.6941193e+02, 2.5211392e+01, -1.3126488e+03, 1.5550037e+03, -5.5625796e+02, 0.0, 0.0, 0.0),
    5: (13.770566, 1.6943044e-03, 5.8387284e-04, -6.110339e-01, 3.2981703e+00, 4.5452862e+00, -9.5025769e+01, 3.5752439e+02, -4.3566512e+02, -4.9986163e+02, 1.7099641e+03, -5.3397842e+02, -2.4302097e+03, 2.9692189e+03, -1.0519779e+03, 0.0, 0.0, 0.0),
    6: (-9.2735613, -1.2687661e-02, 6.5600029e-02, -3.993546e+00, 2.7662832e+01, -1.0746427e+02, 2.0814027e+02, -9.0382098e+01, -3.4607178e+02, 5.2666223e+02, -5.9610228e+01, -2.0918643e+02, -2.2760035e+02, 4.6990557e+02, -1.8876147e+02, 0.0, 0.0, 0.0),
    7: (4.9415628, -2.9122381e-04, -1.4587328e-01, -6.8956715e-01, 1.814715e+00, -1.4924053e+00, -3.6336472e+00, 8.1074652e+00, 6.4400287e-01, -1.0094831e+01, 7.1351575e-01, 3.9420735e+00, 9.9675544e+00, -1.3282818e+01, 4.0021657e+00, 0.0, 0.0, 0.0),
    8: (-4.7044019, -5.6936529e-03, 5.0800318e-01, -2.5517961e+00, 6.0966958e+00, -1.0636619e+01, 1.7045511e+01, -2.3044653e+01, 1.7048333e+01, -3.3856023e-01, -5.4118191e+00, -2.3332002e+00, 3.5833518e+00, 1.5736495e+00, -2.0991156e-01, -3.9407997e+00, 3.3492485e+00, -8.5702982e-01),
    9: (-8.9648675, -4.4392349e-04, -2.9501452e-01, 2.7379255e-01, 4.8296326e-01, -1.2425633e+00, 9.6565405e-01, -1.3907409e-01, -1.2330731e-01, -2.2127214e-01, 3.0145203e-01, -1.7572372e-02, -9.9288339e-02, 4.7756729e-02, -2.8260394e-02, 2.6006812e-02, -1.1739943e-02, 1.966195e-03),
    10: (-10.2180006, -4.1646185e-03, -3.2971178e-01, -8.58568e-02, 7.2894575e-01, -6.0605658e-01, -4.4324046e-02, 2.8772802e-01, -1.1429331e-01, 1.6639582e-02, -1.9597321e-02, 5.657949e-03, 5.5944102e-03, -2.7106581e-03, 5.2569259e-04, -4.4515753e-04, 2.159941e-04, -3.12012e-05),
    11: (-5.5332477, -7.7945874e-04, -2.1034865e-01, 1.5544808e-02, 2.2941316e-01, -1.2638604e-01, -7.7875548e-02, 7.7772829e-02, -6.1079151e-03, -4.3351904e-03, -3.5192692e-03, 1.1379277e-03, 6.2045782e-04, -9.745497e-05, -3.6484632e-05, -4.16578e-05, 2.516943e-05, -3.53958e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575290B2/example-5")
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

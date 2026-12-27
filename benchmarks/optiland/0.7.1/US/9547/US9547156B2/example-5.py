"""US9547156B2/example-5: miniature camera lens, 5 elements, 3.75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.374, 0.66, (1.54488, 54.87)),
    (11.1429, 0.05, None),
    (-48.8711, 0.28, (1.63351, 23.63)),
    (5.133, 0.47, None),  # 5
    (-41.2874, 0.28, (1.61399, 25.48)),
    (14.0917, 0.26, None),
    (-3.0436, 0.71, (1.54488, 54.87)),
    (-0.9006, 0.32, None),
    (-4.3921, 0.41, (1.54488, 54.87)),  # 10
    (1.3381, 0.56, None),
    (INF, 0.31, (1.567, 37.8)),
    (INF, 0.18, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.1901862, -5.9678489e-02, 6.9133354e-01, -4.8831426e+00, 3.3776154e+01, -1.9351408e+02, 8.2141405e+02, -2.5139337e+03, 5.6019741e+03, -9.1746966e+03, 1.0988791e+04, -9.3794369e+03, 5.3948158e+03, -1.8677851e+03, 2.9288377e+02),
    3: (-1716.641, -1.2171319e-01, 6.4256479e-01, -1.1570549e+00, -1.2188704e+00, 7.898004e+00, -9.0620367e+00, -4.1100977e+00, 1.1182654e+01, -1.5886249e+00, 1.0406913e+01, -4.0447728e+01, 4.392684e+01, -1.9159457e+01, 2.8671824e+00),
    4: (-523.63512, -5.9848594e-02, 6.148873e-02, -2.1457141e-01, 8.6704191e+00, -7.7261282e+01, 3.6872026e+02, -1.1488651e+03, 2.536722e+03, -4.1060753e+03, 4.873471e+03, -4.1258351e+03, 2.3500969e+03, -8.0310734e+02, 1.2381925e+02),
    5: (-2.2821528, 4.8879045e-02, -4.22907e-01, 2.0554809e+00, -4.1695212e+00, 1.7945433e+00, 8.295286e+00, -1.3690113e+01, 4.4081346e+00, -1.2223611e-02, 1.1352311e+01, -1.2278622e+01, -3.5252223e+00, 1.02116e+01, -3.8031136e+00),
    6: (-16613091.0, -8.9277437e-02, 5.6698005e-01, -3.4900108e+00, 6.7006545e+00, -2.7286803e+00, -1.1900861e+01, 1.9213039e+01, -4.6723471e+00, -7.5326302e+00, -6.9584014e+00, 2.2529237e+01, -1.5458205e+01, 3.5339822e+00, -1.8488886e-01),
    7: (-5.166905, 6.533565e-03, -5.0718806e-01, 3.5567295e+00, -2.3083415e+01, 1.0250077e+02, -3.2830051e+02, 7.7187532e+02, -1.3383494e+03, 1.7046296e+03, -1.572136e+03, 1.0193849e+03, -4.3976797e+02, 1.131482e+02, -1.3125377e+01),
    8: (-0.80981919, -3.9015593e-02, 1.0487653e-01, 5.6550228e-01, -6.2423555e+00, 2.7330751e+01, -7.7705106e+01, 1.592606e+02, -2.4088747e+02, 2.6873078e+02, -2.1866803e+02, 1.2681451e+02, -4.9961576e+01, 1.2029267e+01, -1.3349668e+00),
    9: (-1.24967806, -5.0509165e-03, 2.9312743e-01, -7.3449983e-01, 3.9294337e+00, -1.5807636e+01, 4.0205017e+01, -7.1158873e+01, 9.2218755e+01, -8.837962e+01, 6.1747339e+01, -3.0420908e+01, 9.9672546e+00, -1.9427208e+00, 1.6986318e-01),
    10: (-3.1158494, -9.6657959e-02, 3.9471047e-01, -1.1425681e+00, 2.9806394e+00, -6.7857101e+00, 1.1977614e+01, -1.5694273e+01, 1.4992139e+01, -1.0320159e+01, 5.0435113e+00, -1.7026091e+00, 3.7684243e-01, -4.9148064e-02, 2.8602585e-03),
    11: (-0.985889546, 6.9987772e-03, -8.5580393e-01, 1.5066008e+00, -1.9518585e+00, 2.8084536e+00, -4.1552249e+00, 4.9292548e+00, -4.2717262e+00, 2.6559634e+00, -1.1739859e+00, 3.6091325e-01, -7.3488422e-02, 8.9169626e-03, -4.8760811e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9547156B2/example-5")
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

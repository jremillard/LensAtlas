"""US12817152B2/example-5: camera lens, 8 elements, 48.849 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 48.849 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.7438, 1.012, (1.711, 30.99)),  # 1
    (9.30341, 4.94, (1.7646, 51.54)),
    (38.26664, 4.235, None),
    (INF, 4.502, None),  # 4: stop
    (-19.72145, 4.093, (1.67791, 31.58)),  # 5
    (-9.09142, 1.043, (1.59223, 40.72)),
    (-16.45048, 1.072, None),
    (-10.95642, 1.0, (1.65926, 32.91)),
    (-16.5654, 10.66, None),
    (-150.57143, 3.476, (1.74074, 53.93)),  # 10
    (-270.74197, 2.131, None),
    (-33.34303, 1.359, (1.9, 25.5)),
    (-59.28765, 0.971, None),
    (-10920.50594, 3.957, (1.99999, 28)),
    (-271.34175, 5.851, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    8: (0.0, -1.3994655e-04, 4.6881691e-05, -3.6797712e-06, -1.1250181e-07, 3.1726988e-08, 2.80098e-09, -5.5908626e-11, -2.1747294e-11, -2.0857581e-12, 1.5009761e-13, 1.1282962e-14, -3.2078743e-16, -9.5036987e-17, -1.2135664e-17, -1.3911605e-18, -2.7079497e-19, 5.9977169e-20),
    9: (0.0, -8.7563548e-05, 3.6977747e-05, -3.2943481e-06, 8.8528401e-08, 1.9983889e-08, 4.6426156e-10, -9.8033759e-11, -3.8580826e-12, -3.8183926e-13, 1.7632345e-15, 4.2868939e-15, 7.4343693e-16, -1.6252247e-16, -1.2066486e-18, 4.942566e-19, 6.3557776e-20, -2.9377627e-21),
    10: (0.0, -6.8169094e-05, -2.9550773e-07, -2.6092955e-09, 5.4827387e-09, 1.1500686e-10, 5.1440612e-12, 1.8719917e-13, 4.4528106e-15, 1.449921e-16, 1.0210713e-18, -2.5811816e-18, -1.6970353e-19, -7.3315059e-21, -1.7122224e-22, 1.8846793e-23, 2.2266919e-24, -6.2620142e-26),
    11: (0.0, -6.851444e-05, -2.9438723e-07, -1.233219e-08, 3.0617007e-09, 5.2436162e-11, 4.6094937e-12, -2.0952761e-13, -1.7513253e-14, -8.0898568e-16, -1.9303835e-17, 6.2221369e-19, 1.2081208e-19, 1.1399414e-20, 2.943835e-22, 9.7661309e-24, -1.0627816e-24, -5.2408732e-26),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12817152B2/example-5")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

"""US12498542B2/example-18: wide-angle lens, 13 elements, 15.3 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 15.3 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (162.4622, 0.8001, (1.59282, 68.62)),  # 1
    (27.6196, 0.7576, None),
    (26.7663, 2.3734, (1.497, 81.61)),
    (11.0818, 11.2736, None),
    (-25.7535, 0.9822, (1.497, 81.61)),  # 5
    (68.0331, 3.57, (1.6393, 44.87)),
    (-21.3003, 0.6851, None),
    (-20.0971, 1.0002, (1.8061, 40.73)),
    (-233.8098, 0.7392, None),
    (246.1223, 4.88, (1.552, 70.7)),  # 10
    (-16.1532, 1.5222, None),
    (-28.1253, 2.1369, (1.497, 81.61)),
    (-15.6125, 0.1001, None),
    (INF, 0.0, None),  # 14: stop
    (47.1587, 4.716, (1.4971, 81.56)),  # 15
    (-17.4558, 0.8561, None),
    (-35.2786, 0.8214, (1.51742, 52.43)),
    (-149.4807, 1.6382, None),
    (89.262, 5.2322, (1.497, 81.61)),
    (-11.6241, 1.3708, (1.62004, 36.26)),  # 20
    (-116.5394, 1.5964, None),
    (-120.9774, 1.0, (1.61881, 63.85)),
    (33.5887, 5.1949, None),
    (52.1161, 6.3753, (1.497, 81.61)),
    (-28977110.1633, 8.9391, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, -1.110223e-16, -6.7581904e-05, -8.604531e-05, 3.9656193e-05, -7.983757e-06, 9.6706399e-07, -7.0836379e-08, -2.4330585e-10, 8.0212456e-10, -7.6763585e-11, -2.665077e-14, 4.3703638e-13, -2.0286612e-14, -7.1892024e-16, 7.3985874e-17, -5.4549945e-19, -8.2216541e-20, 1.8878515e-21),
    9: (0.0, 9.5409791e-19, -3.2556471e-05, 2.240236e-06, 4.7218892e-06, 3.5889751e-08, -9.8636572e-08, 1.4065345e-09, 1.087644e-09, -1.6967536e-11, -6.9171968e-12, 8.6648791e-14, 2.6316602e-14, -2.3428888e-16, -5.9196138e-17, 3.2866788e-19, 7.2668129e-20, -1.8879518e-22, -3.7549808e-23),
    15: (0.0, -8.6736174e-19, -2.4560846e-05, 8.1936357e-06, -6.5783167e-07, -7.1205649e-08, 9.5481248e-09, 9.1141825e-10, 3.656857e-11, -1.3874089e-11, -1.06158e-12, 1.0130126e-13, 6.6221575e-15, -3.9188362e-16, -1.9384011e-17, 7.8595986e-19, 2.7336827e-20, -6.4709532e-22, -1.4454538e-23),
    16: (0.0, -1.5612511e-18, -7.0931151e-06, -7.2588217e-06, 2.2914362e-07, 2.9097326e-07, -2.7788112e-08, -3.7944944e-09, 5.8550454e-10, 2.8034333e-11, -5.5613322e-12, -1.3743424e-13, 2.9516223e-14, 4.3283106e-16, -9.1686562e-17, -7.799567e-19, 1.5727683e-19, 6.0547893e-22, -1.1564039e-22),
    22: (0.0, 1.8431437e-19, 5.6646755e-05, 2.3894133e-06, -1.1100955e-06, -2.0138149e-08, 7.6542137e-09, -2.2742023e-10, 1.8757499e-13, 3.1118968e-12, -3.6192397e-13, -1.60692e-14, 2.3810524e-15, 4.2835502e-17, -7.0729309e-18, -5.8329673e-20, 1.0349109e-20, 3.2130481e-23, -6.0541512e-24),
    23: (0.0, 2.1684043e-20, 1.4126479e-04, -2.2109078e-06, -1.4039837e-06, 3.7406652e-08, 8.4779263e-09, -1.6850722e-10, -3.8485026e-11, -5.5427308e-13, 1.26164e-13, 8.4818733e-15, -2.7032531e-16, -3.3611648e-17, 3.1095413e-19, 5.9492816e-20, -8.7660418e-23, -4.0434544e-23, -9.7495202e-26),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-18")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

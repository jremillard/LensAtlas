"""US12498542B2/example-6: wide-angle lens, 11 elements, 10.31 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.31 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.2657, 2.6652, (1.804, 46.53)),  # 1
    (15.3489, 8.0627, None),
    (113.7313, 1.0, (1.713, 53.94)),
    (13.3093, 1.4907, None),
    (12.1205, 6.5631, (1.963, 24.11)),  # 5
    (11.417, 3.1375, None),
    (-130.6344, 1.1828, (1.75501, 51.16)),
    (19.7228, 0.3372, None),
    (13.1717, 4.2139, (2.001, 29.14)),
    (9.7248, 4.337, (1.60311, 60.64)),  # 10
    (-11.6997, 0.2002, None),
    (INF, 0.6, None),  # 12: stop
    (13.3719, 4.0925, (1.95906, 17.47)),
    (10.7656, 1.8592, (1.6993, 51.11)),
    (17.3428, 0.6069, None),  # 15
    (-50.2403, 2.01, (1.88202, 37.22)),
    (-9.3976, 0.494, None),
    (-7.7673, 1.9557, (1.68893, 31.07)),
    (40.2925, 7.5555, (1.59522, 67.73)),
    (-11.4267, 14.5681, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-20.429358, 3.7472754e-04, 3.6961455e-04, 4.9058778e-04, -1.6448475e-04, 1.740793e-05, -4.0732664e-07, -1.4671064e-08, -4.4832589e-09, 4.233841e-10, -2.4750005e-11, 9.5618675e-12, -1.3306722e-12, 7.331273e-14, -1.468317e-15),
    4: (0.5652266, 4.1067279e-04, 1.1760737e-03, -4.6566748e-04, 3.9394176e-04, -1.42638e-04, 2.3257677e-05, -1.5630856e-06, -2.4934097e-08, 1.3545504e-08, -2.3078942e-09, 3.4496344e-10, -3.0240296e-11, 1.282814e-12, -1.9901381e-14),
    7: (-14.197319, 1.1613268e-04, -1.397383e-04, -1.003824e-04, 2.8716497e-05, -1.2630957e-06, -6.832378e-07, 1.3181986e-08, 1.9709953e-08, -2.3377095e-09, 2.2887325e-09, -8.5644144e-10, 1.2998551e-10, -9.621074e-12, 3.1425568e-13),
    8: (-3.4428996, 2.8102635e-05, 1.2328517e-04, -3.6762301e-04, 1.6249762e-04, -2.6577066e-05, -2.8348969e-06, 1.52122e-06, -5.9313485e-08, -3.7003926e-08, 4.9022342e-09, -5.2972943e-11, -8.4990989e-12, -2.1916182e-12, 2.1128538e-13),
    16: (4.8898228, -3.2777886e-04, 5.4152783e-04, -2.8024858e-04, 1.0229198e-04, -1.6849748e-05, -4.7270127e-07, 6.2157198e-07, 9.7309489e-09, -1.0130245e-08, -5.5545018e-09, 1.5153905e-09, -1.0901659e-10, 1.6264125e-11, -2.461367e-12),
    17: (0.1684053, 2.2943223e-04, -1.5165637e-05, 2.0237259e-04, -1.1558205e-04, 3.8855213e-05, -5.7288855e-06, 7.2305393e-09, 1.0614445e-07, -2.372412e-09, -8.9453616e-10, -3.2402062e-10, 8.0532191e-11, -1.1077188e-12, -2.0676536e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-6")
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

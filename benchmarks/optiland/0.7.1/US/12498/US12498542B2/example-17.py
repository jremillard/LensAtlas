"""US12498542B2/example-17: wide-angle lens, 13 elements, 15.02 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 15.02 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.6071, 6.4833, (1.72916, 54.67)),  # 1
    (23.4306, 4.3493, None),
    (29.1642, 1.2988, (1.497, 81.61)),
    (12.4814, 12.003, None),
    (-30.7204, 1.0, (1.497, 81.61)),  # 5
    (22.6502, 7.4504, (1.54814, 45.78)),
    (-23.0352, 0.9229, None),
    (-18.6408, 1.6624, (1.4971, 81.56)),
    (-1056.2254, 1.2379, None),
    (-854.6292, 5.563, (1.52841, 76.45)),  # 10
    (-18.6329, 0.592, None),
    (INF, 0.8205, None),  # 12: stop
    (-40.0257, 2.6584, (1.497, 81.61)),
    (-16.7871, 0.131, None),
    (42.9238, 4.7756, (1.4971, 81.56)),  # 15
    (-22.4309, 0.1002, None),
    (-44.3181, 1.0002, (1.64769, 33.79)),
    (94.8318, 0.1869, None),
    (62.9022, 4.641, (1.497, 81.61)),
    (-22.3275, 1.008, (1.62004, 36.26)),  # 20
    (-103.1231, 0.1002, None),
    (234.302, 1.0001, (1.8061, 40.73)),
    (31.3188, 6.3776, None),
    (43.1948, 4.3929, (1.51823, 58.9)),
    (-1086.9454, 19.9894, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, 3.1086245e-16, 1.2411544e-04, -9.6902475e-05, 3.6810433e-05, -7.8610042e-06, 1.0162272e-06, -7.2074663e-08, -8.0801248e-10, 8.1017292e-10, -7.3026793e-11, -6.0737784e-14, 4.2247544e-13, -2.019909e-14, -6.8571529e-16, 7.386492e-17, -5.8659202e-19, -8.2148296e-20, 1.9091948e-21),
    9: (0.0, -7.0473141e-20, 1.3215225e-04, 4.6641105e-07, 1.7991075e-07, 2.2650806e-07, -2.8807615e-08, -1.8211724e-09, 3.9255909e-10, 8.4923683e-12, -2.663078e-12, -2.4441984e-14, 1.0410969e-14, 4.2192318e-17, -2.3762747e-17, -3.9738778e-20, 2.9456477e-20, 1.539131e-23, -1.5339651e-23),
    15: (0.0, -1.0408341e-18, -2.7511284e-05, -8.9574492e-06, 1.1579624e-06, 1.0273952e-07, -3.1868311e-08, -5.4863739e-10, 4.8065431e-10, -5.3940975e-12, -3.7905346e-12, 6.9200653e-14, 1.6731695e-14, -3.1700935e-16, -4.1705094e-17, 6.8845442e-19, 5.4396107e-20, -5.9292881e-22, -2.831877e-23),
    16: (0.0, 6.9388939e-19, -7.7142176e-05, -1.2319076e-05, 1.1921638e-06, 3.231377e-07, -3.3540579e-08, -4.4271248e-09, 5.62307e-10, 3.3040108e-11, -5.0931025e-12, -1.5891047e-13, 2.6956337e-14, 4.8555965e-16, -8.4736867e-17, -8.4950425e-19, 1.4770663e-19, 6.4373381e-22, -1.1030227e-22),
    22: (0.0, 2.4394549e-20, -4.748848e-05, 2.5708522e-06, 9.8416902e-07, -1.8371805e-08, -5.3278501e-09, -2.9274433e-11, -4.3406466e-11, 8.4733917e-13, 7.1007013e-13, -4.5659311e-15, -3.898826e-15, 1.2015524e-17, 1.0843937e-17, -1.5983013e-20, -1.535974e-20, 8.5717302e-24, 8.81531e-24),
    23: (0.0, -1.0842022e-20, 2.7887359e-05, -2.6884282e-06, 8.3489995e-07, 8.2484952e-08, -1.5317106e-08, -1.0049862e-09, 1.1471676e-10, 6.3837507e-12, -4.7584856e-13, -2.3716922e-14, 1.1616547e-15, 5.1845233e-17, -1.6366255e-18, -6.1783078e-20, 1.1996977e-21, 3.0962511e-23, -3.3581783e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-17")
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

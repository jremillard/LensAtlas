"""US12436362B2/example-7: telephoto lens, 16 elements, 485.248 mm, f/8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 485.248 / 8.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (121.24923, 1.8, (1.91082, 35.25)),  # 1
    (78.28666, 9.43, (1.64769, 33.79)),
    (-289.02339, 0.5, None),
    (38.28378, 14.492, (1.43875, 94.66)),
    (246.34508, 7.928, None),  # 5
    (164.06147, 1.0, (1.8042, 46.5)),
    (24.44242, 12.54, (1.497, 81.54)),
    (-80.92733, 1.0, (1.90366, 31.34)),
    (176.95895, 35.332, None),
    (INF, 17.899, None),  # 10: stop
    (66.00793, 2.78, (1.53359, 55.47)),
    (-63.13454, 1.0, (1.65113, 55.89)),
    (-372.45451, 4.412, None),
    (-31.76844, 0.25, (1.59833, 20.31)),
    (-47.20192, 1.0, (1.883, 39.22)),  # 15
    (28.25716, 1.019, None),
    (39.80461, 3.771, (1.62588, 35.74)),
    (-19.42901, 2.0, None),
    (-213.17685, 4.216, (1.64769, 33.82)),
    (-13.26079, 1.0, (1.6779, 54.9)),  # 20
    (24.92319, 3.129, None),
    (30.0204, 2.275, (1.59551, 39.23)),
    (-133.93389, 4.775, None),
    (68.44847, 3.02, (1.59551, 39.23)),
    (-20.86447, 1.0, None),  # 25
    (-20.85168, 1.0, (1.88202, 37.22)),
    (62.02351, 67.563, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.065, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    14: (0.0, -8.8206546e-06, -1.8409472e-08, 1.4159901e-08, 1.0050774e-09, 5.5989696e-11, 9.9807842e-13, -5.7167861e-13, -1.6119275e-13, -1.4036792e-14, 4.5771076e-15, -3.7231498e-17, -9.3243758e-17, 9.952368e-18, -1.707316e-19, -2.9233071e-20, -2.3459313e-21, 2.9645619e-23),
    21: (0.0, -1.0049353e-05, -1.4687945e-07, -4.4333846e-08, 2.0885743e-09, 4.2207661e-10, 7.3422866e-11, 9.6178482e-12, -4.1065094e-12, 2.1192318e-13, -7.1032452e-14, 7.2235632e-15, 1.9024575e-16, -2.2213663e-17, 3.6543837e-18, -3.0021422e-19, -1.6558874e-21, 3.8709612e-23),
    26: (0.0, 1.0403441e-05, -2.9249001e-07, 4.4450908e-08, 8.3726727e-09, 6.9806341e-10, -2.8987344e-11, -3.1117767e-11, -2.9268234e-12, 8.3619775e-13, 9.6122885e-14, -2.1421988e-14, -1.1197836e-15, -6.7394808e-17, -1.1766286e-18, 5.5866148e-20, 3.9325286e-21, 6.1902318e-21),
    27: (0.0, 5.5180875e-06, 6.1674693e-07, -1.1720565e-08, -2.8794138e-09, 1.4226458e-10, 1.3087929e-10, 3.7879211e-11, 4.434428e-12, -1.2760516e-12, -2.0157146e-13, 1.2507055e-14, 5.2195876e-16, 8.6911757e-17, -1.0357945e-17, -4.8578985e-20, -7.2196161e-20, -3.7002064e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12436362B2/example-7")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
print(json.dumps(out))

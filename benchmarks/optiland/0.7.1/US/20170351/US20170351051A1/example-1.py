"""US20170351051A1/example-1: camera lens, 10 elements, 22.377 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 22.377 / 2.06

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    7: (0.0, 0.00015073532, -0.00011467085, -2.5158022e-05, 2.7115028e-05, -2.6530657e-06, -2.7494956e-06, 6.4552685e-07, 1.1322721e-07, -4.7857408e-08, -1.0785306e-09, 1.8203001e-09, -7.5189036e-11, -3.8314367e-11, 2.9096315e-12, 4.2481861e-13, -4.1411358e-14, -1.9323433e-15, 2.1635158e-16),
    8: (0.0, 0.00025439114, -9.1808037e-05, 7.5153059e-06, 3.4413909e-05, -9.349384e-06, -2.5271341e-06, 1.2301067e-06, 5.2583751e-08, -7.6395204e-08, 2.89255e-09, 2.6477596e-09, -2.0845725e-10, -5.2489457e-11, 5.4161891e-12, 5.5711588e-13, -6.6500124e-14, -2.4586981e-15, 3.2167677e-16),
    13: (0.0, 0.00011475882, 9.4330279e-05, 4.0970098e-06, -1.6458052e-07, -1.3961895e-08, -8.0154932e-10, 1.6071861e-10, 3.6880972e-11, 4.3306258e-12, 2.2470515e-13, -3.4824709e-14, -1.766062e-14, -1.0771212e-15, -1.8639544e-16, 2.8875371e-17, 4.7797588e-18, 5.1689957e-19, -9.3666797e-20),
    14: (0.0, 2.2255579e-05, 0.00014188125, -5.2116815e-08, -3.3414964e-07, -2.903835e-09, 2.9999049e-09, 4.5010731e-10, 3.7798784e-11, 5.316373e-12, -9.2257398e-13, -2.5562964e-13, 1.1944812e-14, -2.0402486e-15, -1.4848757e-16, 2.8123105e-17, 1.1218178e-17, 1.879516e-19, -1.2793914e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.50599, 1.09, (1.51633, 64.14)),  # 1
    (13.05602, 10.74, None),
    (32.33553, 5.21, (1.883, 40.76)),
    (-17.32, 0.89, (1.68893, 31.07)),
    (INF, 3.73, None),  # 5
    (INF, 3.77, None),  # 6: stop
    (-36.88742, 1.3, (1.84887, 40.12)),
    (120.80883, 0.42, None),
    (INF, 4.56, (1.816, 46.62)),
    (-10.975, 0.91, (1.68893, 31.07)),  # 10
    (446.78, 3.79, (1.883, 40.76)),
    (-15.5086, 2.312, None),
    (-32.42595, 1.75, (1.80312, 40.54)),
    (2385.05256, 5.764, None),
    (-205.25324, 1.1, (1.7847, 26.29)),  # 15
    (33.79, 3.98, (1.804, 46.58)),
    (-96.69231, 10.862, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20170351051A1/example-1")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

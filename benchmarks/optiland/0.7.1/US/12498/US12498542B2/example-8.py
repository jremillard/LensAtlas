"""US12498542B2/example-8: wide-angle lens, 11 elements, 10.36 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.36 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.2374, 1.1554, (1.57135, 52.95)),  # 1
    (16.7655, 1.0, None),
    (-596.4827, 1.0429, (1.62263, 58.16)),
    (18.4514, 0.7345, None),
    (11.7081, 0.8, (1.43875, 94.66)),  # 5
    (6.8564, 3.3317, None),
    (38.2901, 1.0537, (1.68948, 31.02)),
    (16.4409, 0.1926, None),
    (15.4092, 4.0178, (1.95906, 17.47)),
    (18.6792, 4.4237, (1.43875, 94.94)),  # 10
    (-10.163, 0.2003, None),
    (INF, 0.6002, None),  # 12: stop
    (13.1404, 3.2775, (1.95906, 17.47)),
    (8.4586, 1.5826, (1.95375, 32.32)),
    (13.6351, 0.7782, None),  # 15
    (-82.1447, 1.9938, (1.72903, 54.04)),
    (-9.6097, 0.4213, None),
    (-8.8184, 0.9159, (1.59551, 39.24)),
    (23.6165, 3.6822, (1.72916, 54.68)),
    (-15.3592, 13.3555, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (760.07354, 1.2133737e-03, 2.1186708e-04, 4.9729745e-04, -1.6371966e-04, 1.7414233e-05, -4.03544e-07, -1.4666357e-08, -4.5052291e-09, 4.2301926e-10, -2.4761754e-11, 9.6213203e-12, -1.3338187e-12, 7.2097208e-14, -1.3674987e-15),
    4: (0.644124, 1.0768179e-03, 1.2670598e-03, -4.8643401e-04, 3.9520932e-04, -1.4344566e-04, 2.3402243e-05, -1.5605333e-06, -2.3170489e-08, 1.3347199e-08, -2.3075893e-09, 3.4252002e-10, -3.1817175e-11, 1.4854935e-12, -9.9886728e-15),
    7: (5.3037097, -5.1383243e-05, -1.5477494e-04, -1.0621058e-04, 2.6028662e-05, -1.9387719e-06, -6.0458587e-07, 1.3444776e-08, 2.450483e-08, -2.4285996e-09, 2.329349e-09, -8.751547e-10, 1.3036561e-10, -1.0116043e-11, 3.8247607e-13),
    8: (-3.1154684, -1.8206538e-04, 1.0837081e-04, -3.6624396e-04, 1.6342415e-04, -2.8078966e-05, -3.0627888e-06, 1.5839454e-06, -4.8368112e-08, -3.7441908e-08, 4.6830645e-09, -6.7473424e-11, -9.4399356e-12, -2.1293784e-12, 2.7611921e-13),
    16: (7.8973907, -5.8042249e-04, 7.5379702e-04, -2.9356417e-04, 1.0525572e-04, -1.6776585e-05, -5.2380406e-07, 6.2829075e-07, 1.5215079e-08, -9.6467492e-09, -5.5909715e-09, 1.5081937e-09, -1.1188783e-10, 1.6125966e-11, -2.5603166e-12),
    17: (0.3209933, 3.7158491e-04, 7.6248128e-06, 2.3038464e-04, -1.1081637e-04, 3.8775189e-05, -5.8404147e-06, -9.5231242e-09, 1.0983491e-07, -9.8137269e-10, -6.7639654e-10, -3.1729094e-10, 7.9119955e-11, -1.9163445e-12, -3.4295439e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-8")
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

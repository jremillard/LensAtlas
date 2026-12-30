"""Lithography lens with beam splitter cube and concave mirror, 157 nm, NA 0.85, table 17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 40
EPD = 1.0  # no value depends on it
DISTANCE = 38.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 5.46327776e-09, -1.30765283e-13, 1.13332382e-19, -5.00256292e-23, -2.65077311e-27),
    16: (0.0, 5.46327776e-09, -1.30765283e-13, 1.13332382e-19, -5.00256292e-23, -2.65077311e-27),
    23: (0.0, 5.05252484e-09, 1.15142312e-14, 2.50216778e-18, -1.9610323e-22, 5.12365014e-26),
    30: (0.0, 8.39108946e-09, -1.68189505e-14, -6.43811475e-19, -1.00430995e-23, 5.3001092e-28),
    32: (0.0, 2.23694733e-09, -1.121118e-12, 4.82955102e-17, -8.78536507e-22, 2.21694481e-26),
    36: (0.0, 1.28171825e-08, 3.67590616e-13, -2.33985769e-17, -2.02129247e-22, -3.59444322e-26),
    43: (0.0, 2.72386542e-08, -2.06072032e-12, 1.1275627e-16, -3.57576742e-21, 8.75972852e-26),
    51: (0.0, 5.29485036e-08, 2.55632939e-12, -7.84971549e-16, 8.73094078e-20, -3.83247032e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 10.0, 1.55840983),
    (INF, 95.0, None),
    (INF, 70.0, 1.55840983),
    (INF, -72.0, "mirror"),  # 5
    (INF, -1.3, None),
    (-488.10441626, -30.05, 1.55840983),
    (801.633259225, -471.735414324, None),
    (436.399395451, -15.0, 1.55840983),
    (-2434.81680538, -50.943835699, None),  # 10
    (178.866365443, -15.0, 1.55840983),
    (464.49631209, -21.012439653, None),
    (275.601125347, 21.012439653, "mirror"),
    (464.49631209, 15.0, 1.55840983),
    (178.866365443, 50.943835699, None),  # 15
    (-2434.81680538, 15.0, 1.55840983),
    (436.399395451, 471.735414324, None),
    (801.633259225, 30.05, 1.55840983),
    (-488.10441626, 1.3, None),
    (INF, 125.0, 1.55840983),  # 20
    (INF, 52.0, None),
    (INF, -70.0, "mirror"),
    (-427.846696583, -13.914021393, 1.55840983),
    (7249.54372507, -10.000000006, None),
    (INF, -124.531705213, None),  # 25
    (188.294011329, -10.05, 1.55840983),
    (-448.90086496, -64.580019893, None),
    (-4743.07542704, -28.116269532, 1.55840983),
    (298.689021823, -1.3, None),
    (-919.034947465, -37.601624221, 1.55840983),  # 30
    (267.622393967, -260.52526895, None),
    (755.277558968, -10.05, 1.55840983),
    (-179.040084221, -19.322453112, None),
    (-296.257800023, -35.298403549, 1.55840983),
    (498.527196124, -8.974059777, None),  # 35
    (-274.199774099, -11.88701397, 1.55840983),
    (-169.083655862, -30.533101962, None),
    (-223.429669944, -46.333114352, 1.55840983),
    (557.517932602, 6.023651086, None),
    (INF, -7.323651086, None),  # 40
    (-180.272170909, -39.940002425, 1.55840983),
    (-1089.15761215, -10.304626549, None),
    (-3831.79504755, -11.862731666, 1.55840983),
    (-136.00478929, -19.743546725, None),
    (-211.907674146, -46.611908541, 1.55840983),  # 45
    (304.068165518, -1.3, None),
    (-113.450260037, -42.182471107, 1.55840983),
    (-442.656876818, -1.3, None),
    (-153.684144531, -24.346083749, 1.55840983),
    (-576.856700079, -5.22600996, None),  # 50
    (-429.648740736, -31.89756352, 1.55840983),
    (1071.88452636, -1.068, None),
    (INF, -8.9, 1.55840983),
    (INF, -7.99992893, None),  # 54
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136220B2/table-17")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))

"""US12498542B2/example-4: wide-angle lens, 11 elements, 10.36 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.36 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.3324, 1.0181, (1.57135, 52.95)),  # 1
    (12.8822, 1.2912, None),
    (57.9233, 1.0, (1.7725, 49.5)),
    (12.7889, 1.3594, None),
    (10.3688, 3.3066, (1.92286, 18.9)),  # 5
    (10.0431, 3.1608, None),
    (-206.1313, 1.0316, (1.73077, 40.5)),
    (29.2003, 0.7525, None),
    (14.9742, 2.9896, (1.95906, 17.47)),
    (9.4569, 3.3284, (1.59551, 39.24)),  # 10
    (-12.0708, 0.0656, None),
    (INF, 0.8, None),  # 12: stop
    (13.0474, 3.9132, (1.95906, 17.47)),
    (10.0426, 1.08, (1.6516, 58.54)),
    (15.2703, 0.7103, None),  # 15
    (-39.8268, 1.8448, (1.85135, 40.1)),
    (-9.2309, 1.6939, None),
    (-7.9033, 1.1444, (1.69895, 30.13)),
    (145.6462, 5.4185, (1.755, 52.32)),
    (-11.011, 12.3502, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.365756, 1.042752e-03, 4.2946029e-04, 4.9047846e-04, -1.6461577e-04, 1.740353e-05, -4.1121047e-07, -1.4946075e-08, -4.488625e-09, 4.2032567e-10, -2.4403673e-11, 9.5875555e-12, -1.3273457e-12, 7.3200858e-14, -1.494728e-15),
    4: (0.4118828, 1.2105212e-03, 1.3464698e-03, -4.6214341e-04, 3.9356541e-04, -1.42566e-04, 2.3270556e-05, -1.5662097e-06, -2.4779148e-08, 1.3686409e-08, -2.3287081e-09, 3.4463213e-10, -3.025428e-11, 1.2963671e-12, -2.0974791e-14),
    7: (2.1183248, 1.4428686e-04, -1.4351099e-04, -9.336487e-05, 2.8961549e-05, -1.5759048e-06, -6.0893225e-07, 9.6719792e-09, 2.0457177e-08, -2.6705158e-09, 2.2686236e-09, -8.5542269e-10, 1.2987809e-10, -9.6643227e-12, 3.3244045e-13),
    8: (-3.2991422, -4.3597084e-05, 1.4156819e-04, -3.5853138e-04, 1.6264602e-04, -2.7110965e-05, -3.0213814e-06, 1.5820011e-06, -5.5022631e-08, -3.8115632e-08, 4.975766e-09, -1.2269548e-10, -3.3020748e-12, -2.6671782e-12, 3.7288018e-13),
    16: (5.74093, -2.8754099e-04, 5.3966103e-04, -2.8746651e-04, 1.0706646e-04, -1.6908268e-05, -4.8604341e-07, 6.1629113e-07, 1.1247718e-08, -9.6542992e-09, -5.5139013e-09, 1.5132446e-09, -1.0634941e-10, 1.5911914e-11, -2.6054606e-12),
    17: (0.1875829, 2.7662541e-04, -1.4265376e-05, 2.1070085e-04, -1.1177099e-04, 3.9307074e-05, -5.9090627e-06, 3.4414427e-09, 1.0639519e-07, -1.3343289e-09, -6.9385593e-10, -3.3604354e-10, 8.1828674e-11, -1.5985694e-12, -2.8534991e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-4")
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

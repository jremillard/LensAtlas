"""US11567294B2/example-1: camera lens, 7 elements, 20 mm, f/1.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 20 / 1.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.7604, 2.795, (1.70504, 53.34)),  # 1
    (34.4818, 0.2775, None),
    (11.6975, 4.4114, (1.8583, 40.15)),
    (-87.886, 0.8657, (1.72594, 27.23)),
    (7.5646, 2.0219, None),  # 5
    (INF, 0.7249, None),  # 6: stop
    (41.7257, 3.9336, (1.7211, 54.07)),
    (-7.3344, 0.7858, (1.78771, 24.87)),
    (-141.9597, 0.2361, None),
    (48.8223, 4.1994, (1.90008, 23.41)),  # 10
    (-24.527, 1.9573, None),
    (-12.1696, 0.9415, (1.57718, 58.85)),
    (INF, 0.8342, None),
    (INF, 4.3473, (1.48317, 69.78)),
    (INF, 0.004314, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A19
    1: (0.0, 1.51934053633e-20, 2.19863539151e-04, -8.33260192383e-05, -3.36676385745e-06, 5.28389946499e-06, -1.25074420634e-07, -1.80409797357e-07, 5.88861244029e-09, 3.79011591796e-09, -9.08231546668e-11, -4.95835937429e-11, 5.48357698148e-13, 3.74863244715e-13, -7.01738270059e-16, -1.26312681624e-15, 0.0, 0.0),
    2: (0.0, -1.05482521138e-19, 2.98916652443e-04, -9.51437130139e-05, -1.09025196656e-05, 7.83435823064e-06, 2.19445490256e-07, -3.48821830423e-07, 5.68702096588e-10, 8.98748600647e-09, -1.01445402504e-10, -1.33998905344e-10, 1.56244278887e-12, 1.07437161642e-12, -7.79215078621e-15, -3.58889746686e-15, 0.0, 0.0),
    12: (0.0, 4.33059336642e-19, 7.79656713505e-04, 8.97783471078e-05, -3.94785905188e-04, 4.9381973366e-06, 6.56526981672e-05, 8.28319786511e-07, -6.7357561306e-06, -2.0835841124e-07, 4.18277281986e-07, 1.62815275357e-08, -1.51819936205e-08, -6.25859705443e-10, 2.9348723485e-10, 1.21290804345e-11, -2.31332659313e-12, -9.51578137229e-14),
    13: (0.0, -6.87041636081e-19, 9.07722002214e-04, -1.81130627586e-04, -3.12625213881e-04, 5.9146547693e-05, 4.22203140561e-05, -7.83915779074e-06, -3.26322501398e-06, 5.34267757863e-07, 1.53170228605e-07, -2.10057773982e-08, -4.28425968645e-09, 4.7913622351e-10, 6.51906853256e-11, -5.88015694238e-12, -4.12217161943e-13, 2.99593826546e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567294B2/example-1")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))

"""US9182571B2/example-1: miniature camera lens, 5 elements, 0.768 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.768 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.36967, 1.499, (1.7725, 49.6)),  # 1
    (2.84516, 1.301, None),
    (6.34943, 0.645, (1.53391, 55.89)),
    (0.86764, 1.741, None),
    (4.9303, 1.764, (1.63366, 23.81)),  # 5
    (-2.65066, 0.195, None),
    (INF, 0.273, None),  # 7: stop
    (5.77736, 0.539, (1.63366, 23.81)),
    (1.1115, 1.63, (1.53391, 55.89)),
    (-1.5008, 1.3117, None),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.512, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 1.1133239e-01, -1.925234e-01, 2.0642467e-01, 7.6981207e-02, -2.3595131e-01, -8.030718e-03, 1.5297031e-01, -2.2123073e-02, -5.6390468e-02, 1.3663057e-02, 1.2231006e-02, -3.7027998e-03, -1.5317624e-03, 5.237856e-04, 1.0493455e-04, -3.8856389e-05, -2.9252174e-06, 1.1607213e-06),
    4: (-1.0, -4.7955572e-01, 1.818535e+00, -1.3976476e-01, -8.9435835e+00, 1.2347456e+01, 1.1448004e+01, -3.1648347e+01, -2.1030359e+00, 3.9329336e+01, -9.9224058e+00, -2.76151e+01, 1.1514445e+01, 1.1195828e+01, -5.7842627e+00, -2.4451572e+00, 1.4253445e+00, 2.2276164e-01, -1.4035564e-01),
    5: (-1.0, 3.7230898e-02, -1.3358061e-01, 1.4986955e-01, 4.0319225e-01, -7.4777341e-01, -8.9656e-01, 2.4257764e+00, 5.4055287e-01, -4.0231623e+00, 1.0847869e+00, 3.3278282e+00, -1.7796933e+00, -1.7158127e+00, 1.6135725e+00, 1.213125e-01, -6.1229519e-01, 2.6732451e-01, -3.9200097e-02),
    6: (-1.0, -6.0192843e-02, 2.3543398e-01, 4.1194537e-01, -1.5415033e+00, -2.2747227e+00, 9.3899253e+00, 3.9693746e+00, -2.7506591e+01, -2.6824127e+00, 4.6403409e+01, 1.8604539e+00, -4.8052319e+01, -8.6067673e+00, 3.5078398e+01, 1.0616062e+01, -1.7153585e+01, -4.8561604e+00, 4.8157558e+00),
    8: (-1.0, -6.8994385e-03, 2.1456455e-01, -1.053968e+00, 1.6016356e+00, 1.4198036e+01, -4.2840602e+01, -5.005029e+01, 2.8358264e+02, -6.1842225e+01, -7.8219479e+02, 6.6178925e+02, 9.0851711e+02, -1.2834142e+03, -2.3540901e+02, 8.962126e+02, -2.0388022e+02, -1.52963e+02, 4.7346028e+01),
    9: (-1.0, 3.0238434e-01, -8.706028e-01, 3.6311181e-01, 1.4951563e+01, -3.1667615e+01, -3.8311614e+01, 1.598436e+02, -1.7101043e+01, -3.5619365e+02, 2.4959638e+02, 3.656558e+02, -4.489465e+02, -1.1577502e+02, 3.3382956e+02, -6.6131683e+01, -8.8089448e+01, 4.254752e+01, -3.8361631e+00),
    10: (-1.0, 1.8738006e-01, -6.9579789e-01, 4.011867e-01, 4.6697714e+00, -9.365661e+00, -9.7339793e+00, 3.6878004e+01, 2.9908827e+00, -7.168209e+01, 2.1547035e+01, 7.7249941e+01, -3.7884641e+01, -4.878527e+01, 2.996479e+01, 1.6076027e+01, -1.1214182e+01, -2.2772033e+00, 1.7089802e+00),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9182571B2/example-1")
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

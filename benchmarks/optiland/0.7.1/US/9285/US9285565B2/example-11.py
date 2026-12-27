"""US9285565B2/example-11: miniature camera lens, 5 elements, 3.678 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.678 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.45333, 0.58, (1.54488, 54.87)),
    (37.05043, 0.115, None),
    (-2.75307, 0.256, (1.6335, 23.62)),
    (-9.294, 0.15, None),  # 5
    (2.81696, 0.271, (1.6335, 23.62)),
    (2.53164, 0.486, None),
    (-3.28064, 0.662, (1.54488, 54.87)),
    (-1.09204, 0.411, None),
    (20.83069, 0.29, (1.54488, 54.87)),  # 10
    (1.22541, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.518, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-2.323637, 5.4722185e-02, -6.8024343e-01, 7.2528309e+00, -2.9226335e+01, 5.7462578e+01, -4.8044827e+01, -5.3164349e+00, 1.1722989e+01, 5.8248637e+01, -7.7326394e+01, 6.9414046e+00, 3.2760609e+01, -1.3873476e+01),
    3: (9.000009, -4.6078973e-01, 5.3585321e+00, -3.1022178e+01, 1.0400421e+02, -1.7078985e+02, -6.7821612e+01, 9.0157486e+02, -1.7452175e+03, 1.3370954e+03, 2.1900343e+02, -1.1637581e+03, 7.997572e+02, -1.8782466e+02),
    4: (-29.976128, 2.0703729e-01, 5.2454329e-01, -5.5497708e+00, 2.2472309e+01, -4.9321876e+01, 6.0013445e+01, -4.1763526e+01, 2.5807345e+01, -7.5555948e+00, -5.4715052e+01, 1.0547559e+02, -7.3949492e+01, 1.8526761e+01),
    5: (-10.0820219, 2.8115042e-01, 1.326707e+00, -8.7064891e+00, 2.4381066e+01, -4.464612e+01, 8.2976354e+01, -1.5561894e+02, 1.7943996e+02, -6.0505575e+01, -5.3258952e+01, 2.5380848e+00, 6.3541875e+01, -3.1604271e+01),
    6: (-2.6760252, -3.7079569e-01, 1.0652229e+00, 1.2615067e+00, -2.0305351e+01, 3.9098254e+01, 4.207438e+01, -2.2137795e+02, 1.7078668e+02, 2.1088431e+02, -3.0385289e+02, -1.1520189e+02, 3.3073934e+02, -1.3539848e+02),
    7: (1.7354863, -1.2020443e-01, -2.1407914e-01, 1.2386329e+00, -3.6151132e+00, 1.6649009e+00, 1.5306251e+01, -2.8400211e+01, -2.3074044e+01, 1.4066778e+02, -2.0894248e+02, 1.5599279e+02, -6.0314448e+01, 9.6731979e+00),
    8: (-5.7156209, -1.8807894e-01, 3.1676856e+00, -1.6025368e+01, 3.2044843e+01, -6.8417015e+00, -7.4385954e+01, 1.0521957e+02, -9.6840804e+00, -7.5780327e+01, 2.9929066e+01, 4.1916968e+01, -3.8935699e+01, 9.535096e+00),
    9: (-0.66488221, 2.4837318e-01, 2.9264506e-01, -3.1087997e+00, 5.1166184e+00, 6.7496213e+00, -3.7229249e+01, 5.9203523e+01, -4.1844304e+01, 7.4543893e-01, 2.2280695e+01, -1.7560871e+01, 6.0285579e+00, -8.1853922e-01),
    10: (8.9965989, -4.5057325e-01, 1.1915806e-01, 5.8979069e-01, -5.474962e-01, 1.2612197e-01, -1.012191e-01, 1.5503095e-01, -4.9662597e-02, 7.8319519e-03, -3.2074252e-02, 2.6665226e-02, -8.097565e-03, 8.6517912e-04),
    11: (-1.24642878, -8.067777e-01, 7.2229474e-01, 1.2234304e-01, -6.4398338e-01, 6.4460228e-01, -4.7469074e-01, 2.3918694e-01, -5.6078749e-02, 1.1446156e-02, -2.0374439e-02, 1.4626911e-02, -4.1983275e-03, 4.3779987e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285565B2/example-11")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

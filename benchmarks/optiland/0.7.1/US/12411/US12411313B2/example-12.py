"""US12411313B2/example-12: wide-angle lens, 17 elements, 10.04 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 10.04 / 1.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.2296, 1.493, (1.77317, 50.68)),  # 1
    (19.4157, 9.4349, None),
    (490.6527, 1.9547, (1.51599, 64.39)),
    (11.4411, 7.2633, None),
    (35.6151, 2.0, (1.64111, 59.45)),  # 5
    (14.2103, 12.3314, (1.6801, 31.42)),
    (-13.3443, 1.2, (2, 28)),
    (-21.8396, 0.601, None),
    (-16.9174, 5.2067, (1.51599, 64.39)),
    (-10.7737, 1.2, (1.98323, 29.68)),  # 10
    (-15.1451, 0.4114, None),
    (-16.0303, 5.059, (2.00006, 18.53)),
    (-17.5498, 1.0, None),
    (INF, 2.1901, None),  # 14: stop
    (54.6773, 8.9634, (1.76048, 54.7)),  # 15
    (-12.3527, 1.21, (1.71174, 34.96)),
    (-30.9333, 0.1967, None),
    (-27.5805, 6.3305, (1.60237, 61.06)),
    (-9.2549, 1.175, (1.88225, 31.26)),
    (-90.5247, 2.6218, (1.56505, 62.5)),  # 20
    (-17.2247, 0.4711, None),
    (-15.5541, 2.2057, (1.91783, 19.11)),
    (-13.418, 2.2477, None),
    (1370.2636, 2.0001, (2.00001, 15)),
    (259.4181, 6.5617, None),  # 25
    (-229.4996, 5.676, (1.43299, 91.45)),
    (-16.7192, 1.8604, None),
    (-6.0305, 1.5, (1.93968, 34.03)),
    (-6.7831, 3.9924, None),
    (INF, 2.85, (1.5168, 64.2)),  # 30
    (INF, 1.0366, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (2.845863, 0.0, 1.2296197e-04, -1.0624154e-05, 5.714976e-07, -2.957352e-08, -1.8417524e-09, 4.1282192e-10, -1.478651e-11, -2.0330401e-13, -2.7567062e-14, 3.4814398e-15, -2.8750456e-18, -6.5819706e-18, 1.4618854e-19),
    4: (-4.5644005, 0.0, 4.1677373e-04, -1.3708874e-05, -1.3689759e-06, 1.0786013e-08, 6.5196388e-09, 1.855578e-10, -1.5917984e-11, -1.3212628e-12, -2.8906728e-13, 5.2028291e-14, -2.5442044e-15, 3.0300794e-17, -3.3179282e-20),
    9: (-3.8839303, 0.0, -1.0092415e-04, 4.6743005e-06, -1.3757696e-06, 3.9008768e-07, -3.3440779e-08, -2.3079136e-09, 3.7363198e-10, 3.8920722e-11, -6.4753354e-12, -2.0044316e-13, 7.3630727e-14, -4.3691065e-15, 9.0525637e-17),
    24: (16811.986, 2.5348776e-19, -1.8964672e-04, -1.1913592e-05, 3.3033376e-06, -4.034493e-07, -4.4339604e-08, 1.1661376e-08, 1.4018493e-10, -1.4510285e-10, 2.3329722e-12, 9.9323647e-13, -3.7307632e-14, -2.4624139e-15, 1.2740937e-16),
    25: (-3600.8985, -1.6029838e-18, -1.5202093e-04, -1.6598193e-05, 4.8424979e-06, -7.928711e-07, 2.0692225e-08, 9.112155e-09, -4.071783e-10, -9.8857977e-11, 5.7703565e-12, 6.248534e-13, -5.6487573e-14, 3.7353781e-16, 4.821525e-17),
    28: (-0.7731718, -7.8810696e-20, -6.9178346e-04, 1.6833792e-04, 2.8286805e-05, -2.9417072e-06, -4.641392e-07, 3.2870532e-08, 4.3304745e-09, -2.3751818e-10, -2.3370943e-11, 1.0555856e-12, 6.2431763e-14, -2.2141178e-15, -4.0040182e-17),
    29: (-1.39813155, 1.4208854e-19, -3.3872471e-04, -3.9524306e-05, 3.2972617e-05, 7.5703721e-07, -6.6900395e-07, 5.0068289e-09, 6.8375545e-09, -2.4025398e-10, -3.3079914e-11, 2.0646965e-12, 4.177705e-14, -5.6673105e-15, 1.1247535e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-12")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))

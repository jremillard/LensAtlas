"""US11350019B2/example-11: thirteen-element lens at two focus positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = [(12.364, 3.0, 2.5), (12.281, 2.85, 2.65)]  # f, d15, d18

ASPHERES = {  # K, then A3 to A20
    3: (0,
        1.3230605e-03, 1.2541413e-04, -1.3201372e-06, -1.9739244e-06, -3.420091e-08,
        4.7416691e-09, 5.4888531e-10, 3.3458225e-11, 6.3498957e-13, -8.7832635e-14,
        -1.5775151e-14, -1.4908716e-15, -8.3946085e-17, -1.2724823e-18, 5.2897063e-19,
        7.3748167e-20, 4.6750444e-21, -4.8191017e-22),
    4: (0,
        9.2035101e-04, 4.6369478e-04, -9.4603622e-05, 1.2954932e-05, -7.4907824e-07,
        -5.4318637e-08, 4.2259628e-10, 2.2710119e-10, 3.6953308e-11, 2.8135545e-12,
        1.5961702e-13, -5.9593045e-15, -2.1578931e-15, -4.0540339e-16, -2.6211101e-17,
        -1.2155642e-18, -1.0499362e-19, 6.6203601e-20),
    19: (0,
         -4.6263089e-04, 6.1996285e-04, -1.138522e-04, -4.1079547e-06, 2.0108284e-05,
         -4.9798769e-06, -3.6734977e-08, 1.990191e-07, -2.0516528e-08, -2.7308354e-09,
         5.3072158e-10, 4.9891057e-12, -5.3603026e-12, 1.976659e-13, 2.2776507e-14,
         -1.5951395e-15, -5.9797942e-17, 6.9173431e-18),
    20: (0,
         -2.9974358e-04, 6.820169e-04, -1.9487076e-04, 8.6388187e-05, -2.5115185e-05,
         4.1720939e-06, 5.5818806e-07, -3.7664301e-07, 3.7236667e-08, 8.3672455e-09,
         -1.7741678e-09, -3.7469387e-11, 2.9833973e-11, -9.952792e-13, -2.2692254e-13,
         1.3684694e-14, 6.8636161e-16, -5.3914226e-17),
}  # fmt: skip


def rows(d15, d18):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 25."""
    return [
        (30.0015, 1.5, (1.53996, 59.46)),
        (12.9998, 3.0, None),
        (39.99938, 1.5, (1.61881, 63.85)),
        (12.49994, 5.0, None),
        (INF, 1.5, (1.43875, 94.66)),
        (20.12053, 6.483, None),
        (27.51761, 5.01, (1.883, 40.76)),
        (-15.72989, 1.0, (1.6727, 32.1)),
        (1000.36013, 4.0, None),
        (INF, 1.8, None),
        (-19.96358, 1.0, (1.51742, 52.43)),
        (-33.90803, 1.0, None),
        (23.83832, 1.01, (1.804, 46.58)),
        (8.72066, 4.0, (1.59522, 67.73)),
        (-56.64476, d15, None),
        (23.74193, 1.21, (1.72916, 54.68)),
        (11.62703, 5.5, (1.59522, 67.73)),
        (-16.42237, d18, None),
        (-8.28968, 1.9, (1.4971, 81.56)),
        (-8.87568, 0.1, None),
        (-56.90339, 1.26, (1.91082, 35.25)),
        (19.99991, 5.75, (1.497, 81.54)),
        (-39.05649, 10.111, None),
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11350019B2/example-11")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            is_stop=i == 10,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for n, (focal, *spaces) in enumerate(POSITIONS, start=1):
    out[f"f_{n}"] = value(build(rows(*spaces), focal / 2.88).paraxial.f2())
print(json.dumps(out))

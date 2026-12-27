"""US9207436B2/example-3: miniature camera lens, 5 elements, 3.963 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.963 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.204, None),  # 1: stop
    (1.48458, 0.677, (1.54488, 54.87)),
    (13.0, 0.047, None),
    (28.16279, 0.283, (1.63351, 23.63)),
    (3.72167, 0.47, None),  # 5
    (-36.43504, 0.287, (1.61399, 25.48)),
    (19.38948, 0.303, None),
    (-3.01787, 0.703, (1.54488, 54.87)),
    (-0.86403, 0.273, None),
    (-6.32147, 0.364, (1.54488, 54.87)),  # 10
    (1.3319, 0.557, None),
    (INF, 0.308, (1.567, 37.8)),
    (INF, 0.51, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.17782156, -6.8826849e-02, 6.977929e-01, -4.9058778e+00, 3.3755222e+01, -1.9351474e+02, 8.2142906e+02, -2.5139133e+03, 5.6019846e+03, -9.1746707e+03, 1.0988746e+04, -9.379504e+03, 5.3948375e+03, -1.8678209e+03, 2.9296085e+02),
    3: (-1949.072, -1.3390929e-01, 6.3294741e-01, -1.1298092e+00, -1.1794903e+00, 7.923111e+00, -9.0747092e+00, -4.1428303e+00, 1.1134401e+01, -1.6092018e+00, 1.0423502e+01, -4.0365076e+01, 4.3992727e+01, -1.928817e+01, 2.737421e+00),
    4: (-52.04113, -5.1923298e-02, 7.8505267e-02, -2.2137331e-01, 8.6571778e+00, -7.725898e+01, 3.6874646e+02, -1.1488111e+03, 2.5367431e+03, -4.106119e+03, 4.8733704e+03, -4.1258346e+03, 2.3500222e+03, -8.0310561e+02, 1.2379759e+02),
    5: (-0.84056209, 5.0244951e-02, -4.4433446e-01, 2.0482621e+00, -4.1722364e+00, 1.7817881e+00, 8.2829414e+00, -1.36973e+01, 4.4091365e+00, 1.2947379e-02, 1.1384749e+01, -1.227941e+01, -3.7066537e+00, 1.0250071e+01, -3.8604308e+00),
    6: (-11555680.0, -1.0243281e-01, 6.0759897e-01, -3.5504299e+00, 6.6641721e+00, -2.6939549e+00, -1.1826965e+01, 1.9245515e+01, -4.6267131e+00, -7.5529588e+00, -6.9993274e+00, 2.2442555e+01, -1.5616885e+01, 3.5672499e+00, 3.7025774e-02),
    7: (14.260374, 1.4840789e-02, -5.2709696e-01, 3.5555155e+00, -2.3090905e+01, 1.0249533e+02, -3.2829496e+02, 7.7189684e+02, -1.3383421e+03, 1.7046279e+03, -1.5721433e+03, 1.0193762e+03, -4.3976658e+02, 1.1314538e+02, -1.3119108e+01),
    8: (-0.47247771, -6.5461871e-02, 1.3377813e-01, 5.5904033e-01, -6.2412366e+00, 2.7327201e+01, -7.77069e+01, 1.5925998e+02, -2.4088768e+02, 2.6873205e+02, -2.186672e+02, 1.2681453e+02, -4.9961128e+01, 1.2028806e+01, -1.3351231e+00),
    9: (-1.21926555, 6.8567718e-03, 2.8567717e-01, -7.1405371e-01, 3.9352317e+00, -1.5808178e+01, 4.0201332e+01, -7.1161338e+01, 9.2219078e+01, -8.8379875e+01, 6.1746715e+01, -3.042062e+01, 9.9672582e+00, -1.9426341e+00, 1.7001383e-01),
    10: (-2.8794301, -1.0327202e-01, 4.032637e-01, -1.1400402e+00, 2.981563e+00, -6.7855706e+00, 1.1977572e+01, -1.5694399e+01, 1.4992106e+01, -1.0320217e+01, 5.0434958e+00, -1.7026099e+00, 3.7684323e-01, -4.9146421e-02, 2.8610189e-03),
    11: (-1.0066138407, 1.2967763e-02, -8.6409839e-01, 1.5063932e+00, -1.9509647e+00, 2.8088172e+00, -4.1551012e+00, 4.9292956e+00, -4.271718e+00, 2.6559612e+00, -1.1739888e+00, 3.609112e-01, -7.3490473e-02, 8.917183e-03, -4.8731532e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207436B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

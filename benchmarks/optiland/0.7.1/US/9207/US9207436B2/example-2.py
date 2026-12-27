"""US9207436B2/example-2: miniature camera lens, 5 elements, 3.817 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.817 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.204, None),  # 1: stop
    (1.46815, 0.663, (1.54488, 54.87)),
    (7.8, 0.047, None),
    (35.55561, 0.281, (1.63351, 23.63)),
    (4.69346, 0.471, None),  # 5
    (-31.90267, 0.281, (1.61399, 25.48)),
    (13.81823, 0.257, None),
    (-3.31161, 0.702, (1.54488, 54.87)),
    (-0.86653, 0.292, None),
    (-8.08175, 0.333, (1.54488, 54.87)),  # 10
    (1.31136, 0.557, None),
    (INF, 0.308, (1.567, 37.8)),
    (INF, 0.504, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.17085831, -6.2889498e-02, 6.9912586e-01, -4.9053998e+00, 3.3756239e+01, -1.9351399e+02, 8.2142901e+02, -2.5139137e+03, 5.6019844e+03, -9.1746701e+03, 1.0988749e+04, -9.3795023e+03, 5.3948385e+03, -1.8678213e+03, 2.929545e+02),
    3: (-1258.2978, -1.1806216e-01, 6.3723176e-01, -1.1387155e+00, -1.1939865e+00, 7.9105453e+00, -9.0812002e+00, -4.1422795e+00, 1.1138861e+01, -1.6032181e+00, 1.0428845e+01, -4.0362147e+01, 4.3990665e+01, -1.9294192e+01, 2.7252688e+00),
    4: (-12.824317, -6.7525323e-02, 7.2585715e-02, -2.1715395e-01, 8.6652836e+00, -7.7253596e+01, 3.6874601e+02, -1.1488184e+03, 2.5367332e+03, -4.1061299e+03, 4.8733606e+03, -4.1258404e+03, 2.3500216e+03, -8.0309986e+02, 1.2380897e+02),
    5: (-1.057351587, 5.7142166e-02, -4.3867252e-01, 2.0496271e+00, -4.1722816e+00, 1.7830192e+00, 8.2870253e+00, -1.3691103e+01, 4.4178092e+00, 2.1962515e-02, 1.1390559e+01, -1.2275621e+01, -3.6992299e+00, 1.0246153e+01, -3.8758326e+00),
    6: (-11520110.0, -1.0235795e-01, 6.1298243e-01, -3.5428145e+00, 6.6643452e+00, -2.6991306e+00, -1.1831486e+01, 1.924186e+01, -4.6273549e+00, -7.5500625e+00, -6.992771e+00, 2.2451172e+01, -1.5603718e+01, 3.5802007e+00, 5.0385827e-02),
    7: (19.567616, 2.0338887e-02, -5.2475535e-01, 3.5556845e+00, -2.3090696e+01, 1.0249542e+02, -3.2829502e+02, 7.7189672e+02, -1.3383423e+03, 1.7046276e+03, -1.5721436e+03, 1.0193758e+03, -4.3976708e+02, 1.1314501e+02, -1.3119466e+01),
    8: (-0.5370523, -6.6262763e-02, 1.3859617e-01, 5.6093404e-01, -6.2408389e+00, 2.7327266e+01, -7.7706797e+01, 1.5926012e+02, -2.4088754e+02, 2.6873216e+02, -2.1866709e+02, 1.2681462e+02, -4.9961065e+01, 1.2028841e+01, -1.3350896e+00),
    9: (-1.20997709, 7.7977661e-03, 2.8161662e-01, -7.1694642e-01, 3.9361195e+00, -1.5806584e+01, 4.0202364e+01, -7.1160835e+01, 9.221927e+01, -8.8379827e+01, 6.1746712e+01, -3.0420638e+01, 9.967237e+00, -1.9426521e+00, 1.7000005e-01),
    10: (-3.0866345, -1.023414e-01, 4.037266e-01, -1.1400046e+00, 2.9815252e+00, -6.7855852e+00, 1.1977567e+01, -1.5694401e+01, 1.4992105e+01, -1.0320218e+01, 5.0434955e+00, -1.7026102e+00, 3.7684305e-01, -4.9146549e-02, 2.8609184e-03),
    11: (-1.005538473, 1.7270034e-02, -8.633975e-01, 1.5067905e+00, -1.9508506e+00, 2.8088419e+00, -4.155098e+00, 4.9292954e+00, -4.2717184e+00, 2.6559611e+00, -1.1739889e+00, 3.6091117e-01, -7.3490494e-02, 8.9171741e-03, -4.8732012e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207436B2/example-2")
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

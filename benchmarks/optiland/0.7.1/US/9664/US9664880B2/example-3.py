"""US9664880B2/example-3: miniature camera lens, 5 elements, 4.139 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.139 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.209, None),  # 1: stop
    (1.52586, 0.729, (1.54488, 54.87)),
    (-12.82796, 0.047, None),
    (86.44718, 0.274, (1.63351, 23.63)),
    (2.53833, 0.471, None),  # 5
    (-57.58008, 0.276, (1.63351, 23.63)),
    (-271.51584, 0.299, None),
    (-2.34243, 0.684, (1.54488, 54.87)),
    (-1.01046, 0.29, None),
    (3.29316, 0.304, (1.54488, 54.87)),  # 10
    (0.97829, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.615, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.23939274, 1.8013197e-01, -3.5080807e+00, 3.507283e+01, -2.2420291e+02, 9.8667717e+02, -3.0959981e+03, 7.0764082e+03, -1.1895691e+04, 1.4624057e+04, -1.2810113e+04, 7.5615482e+03, -2.6870831e+03, 4.3263315e+02),
    3: (5.6542484, -1.6193216e-01, 7.8827469e-01, -3.455097e+00, 9.2324617e+00, -9.5919241e+00, -4.2291856e+00, 1.2899764e+01, -3.2495187e+00, 1.4211528e+01, -5.4342233e+01, 6.192963e+01, -2.8130977e+01, 4.052671e+00),
    4: (-348648.51, -2.0789592e-01, 1.5123064e-01, 9.7752461e+00, -9.005012e+01, 4.414215e+02, -1.4139496e+03, 3.2058956e+03, -5.3235081e+03, 6.4837483e+03, -5.6367923e+03, 3.2959493e+03, -1.1543534e+03, 1.8196227e+02),
    5: (1.387431, -1.5390405e-01, 6.8238913e-01, -1.6493256e+00, 6.1148601e-01, 7.6659615e+00, -1.5556316e+01, 7.3497739e+00, 8.3873198e-01, 1.1682145e+01, -1.5199625e+01, -3.0885669e+00, 9.6642183e+00, -2.705346e+00),
    6: (-73713.647, -1.1545524e-01, -1.8035679e+00, 6.3430045e+00, -6.5418892e+00, -9.0515039e+00, 2.3124174e+01, -7.1615663e+00, -9.4001433e+00, -1.2275913e+01, 3.3582864e+01, -2.0628335e+01, 3.7596239e+00, -9.1587722e-02),
    7: (54012.271, -5.4324249e-01, 3.8363133e+00, -2.585461e+01, 1.1916335e+02, -3.9342339e+02, 9.4995656e+02, -1.6905362e+03, 2.2102066e+03, -2.0922987e+03, 1.3922535e+03, -6.1627029e+02, 1.6281393e+02, -1.947708e+01),
    8: (-9.5974849, -2.3624405e-01, 1.2171747e+00, -7.5921328e+00, 3.1973888e+01, -9.3142637e+01, 1.9618678e+02, -3.0446458e+02, 3.4847103e+02, -2.910418e+02, 1.7326383e+02, -7.000913e+01, 1.7263612e+01, -1.9626527e+00),
    9: (-2.9728773, -1.5469286e-01, -3.3403795e-01, 4.3713945e+00, -1.852883e+01, 4.8225638e+01, -8.7566817e+01, 1.1651526e+02, -1.1462316e+02, 8.21659e+01, -4.1540057e+01, 1.3970659e+01, -2.7892915e+00, 2.4810068e-01),
    10: (-166.53218, -2.6524586e-02, -9.6611765e-01, 3.4368678e+00, -7.9820294e+00, 1.4356946e+01, -1.9322443e+01, 1.8943019e+01, -1.3378663e+01, 6.7106494e+00, -2.3250434e+00, 5.2826756e-01, -7.0917296e-02, 4.2837887e-03),
    11: (-4.0941325, -7.6322721e-01, 1.5407165e+00, -2.1676839e+00, 3.2746815e+00, -4.9848337e+00, 6.0673909e+00, -5.3967558e+00, 3.4438373e+00, -1.5622349e+00, 4.9290206e-01, -1.0300502e-01, 1.2828648e-02, -7.2048908e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9664880B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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

"""US20080198475A1/embodiment-3: zoom lens, 21 elements, 24.7 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 24.7 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    7: (0.0, 1.2736009e-05, -6.7365016e-09, -7.1808301e-11, 7.8825874e-13, -2.6948768e-15, 3.7189316e-18),
    33: (0.0, 1.7495023e-05, 3.8801483e-09, -1.1234198e-10, 1.0535738e-12, -4.6012946e-15, 7.3037374e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (504.081, 1.8, (1.84666, 23.78)),  # 1
    (71.854, 0.01, (1.514, 42.83)),
    (71.854, 7.7, (1.83481, 42.72)),
    (584.881, 0.15, None),
    (50.971, 6.5, (1.83481, 42.72)),  # 5
    (117.843, 2.778, None),
    (98.067, 1.25, (1.7725, 49.36)),
    (16.107, 9.33, None),
    (-30.479, 1.0, (1.8042, 46.5)),
    (73.121, 0.29, None),  # 10
    (49.985, 6.96, (1.84666, 23.78)),
    (-43.586, 2.66, None),
    (-19.82, 1.0, (1.7725, 49.62)),
    (-34.419, 15.202, None),
    (INF, 1.7, None),  # 15: stop
    (44.559, 1.0, (1.883, 40.8)),
    (22.781, 0.01, (1.514, 42.83)),
    (22.781, 8.54, (1.72, 50.34)),
    (-90.909, 0.15, None),
    (141.075, 3.06, (1.83481, 42.72)),  # 20
    (-154.416, 2.02, None),
    (-46.164, 1.1, (1.90366, 31.32)),
    (-191.269, 8.124, None),
    (36.148, 7.7, (1.497, 81.61)),
    (-52.812, 0.25, None),  # 25
    (66.234, 4.2, (1.497, 81.61)),
    (-84.106, 0.76, None),
    (-100, 0.95, (1.90366, 31.32)),
    (73.539, 0.01, (1.514, 42.83)),
    (73.539, 8.1, (1.48749, 70.44)),  # 30
    (-23.33, 0.01, (1.514, 42.83)),
    (-23.33, 1.45, (1.7725, 49.36)),
    (296.121, 5.0, None),
    (-61.29, 3.88, (1.834, 37.34)),
    (-32.148, 36.8251, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20080198475A1/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))

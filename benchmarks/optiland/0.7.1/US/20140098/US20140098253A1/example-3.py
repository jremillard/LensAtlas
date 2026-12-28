"""US20140098253A1/example-3: zoom lens, 12 elements, 11 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 11 / 4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 2.2514e-05, -6.3808e-08, 4.2156e-11, 1.4451e-13),
    2: (-0.47832, 9.5239e-06, -6.2835e-08, 2.4304e-09, -4.1669e-11),
    17: (0.0, 2.6963e-05, 3.6258e-07, -5.2493e-09, 1.9541e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.214, 2.3, (1.58313, 59.4)),  # 1
    (8.89, 9.13, None),
    (-43.823, 1.2, (1.7725, 49.6)),
    (16.692, 2.56, None),
    (24.841, 3.7, (1.91082, 35.3)),  # 5
    (-110.63, 19.65, None),
    (-130.232, 1.28, (1.6968, 55.5)),
    (-36.876, 3.5, None),
    (INF, 2.0, None),  # 9: stop
    (11.211, 4.49, (1.51742, 52.4)),  # 10
    (-14.765, 0.8, (1.883, 40.8)),
    (14.95, 0.4, None),
    (11.819, 4.14, (1.53172, 48.8)),
    (-17.101, 0.67, None),
    (31.522, 6.71, (1.497, 81.5)),  # 15
    (-7.227, 0.67, (1.854, 40.4)),
    (-26.546, 1.3, None),
    (43.166, 0.8, (1.834, 37.2)),
    (18.139, 5.78, None),
    (62.546, 6.85, (1.62588, 35.7)),  # 20
    (-12.15, 1.0, (1.83481, 42.7)),
    (-50.363, 11.04, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20140098253A1/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

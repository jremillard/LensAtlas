"""US8625209B2/example-1: camera lens, 10 elements, 40 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 40 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (2.6658, -3.28165e-05, -1.03604e-07, 6.06737e-10, -5.08467e-12),
    9: (121.722, -3.31295e-05, 7.94669e-08, -2.33348e-09, 1.71099e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.6812, 6.0, (1.79504, 28.69)),  # 1
    (50.7289, 1.0, None),
    (52.2884, 2.0, (1.743997, 44.78)),
    (13.4073, 5.0, None),
    (-2376.0313, 1.5, (1.620411, 60.29)),  # 5
    (34.7824, 1.0, None),
    (28.2031, 3.0, (1.62299, 58.22)),
    (307.4304, 5.9024, None),
    (-149.4637, 5.0, (1.7725, 49.61)),
    (-12.4323, 2.0, (1.66446, 35.91)),  # 10
    (224.4871, 13.66598, None),
    (INF, 2.0, None),  # 12: stop
    (-54.2954, 3.0, (1.5168, 64.12)),
    (-26.6795, 0.2717, None),
    (89.5597, 4.0, (1.49782, 82.56)),  # 15
    (-36.6907, 9.1262, None),
    (32.7548, 1.5, (1.75692, 31.59)),
    (22.7451, 2.5, None),
    (-253.5488, 3.5, (1.48749, 70.45)),
    (-51.9404, 39.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8625209B2/example-1")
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

"""US8102607B2/example-1: miniature camera lens, 4 elements, 3.79 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.79 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    1: (-0.002373, 0.05306, -0.4735, 2.159, -5.454, 6.947, -3.843, -0.03133),
    2: (98830.0, -0.01526, -0.1014, -0.1728, 0.09344, -0.404, 0.4457, 0.0),
    4: (-1000.0, 0.03056, -0.006841, -0.1207, -0.5793, 1.792, -0.151, 0.0),
    5: (0.2435, 0.1304, -0.5488, 4.486, -14.42, 19.07, 2.331, -13.97),
    6: (-0.1408, -0.8182, 4.452, -24.52, 70.7, -90.18, 0.3682, 66.11),
    7: (0.02819, -0.5554, 1.442, -3.605, 6.169, -5.609, 2.287, -0.1343),
    8: (-0.08585, -0.4115, 0.3714, -0.2949, 0.1714, -0.06389, 0.01301, -0.001087),
    9: (-0.0271, -0.2498, 0.1253, -0.05793, 0.01517, -0.001729, -4.699e-05, 1.355e-05),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.149, 0.614, (1.531, 56)),  # 1
    (206.194, 0.018, None),
    (INF, 0.025, None),  # 3: stop
    (215.053, 0.322, (1.6142, 26)),
    (2.79, 0.451, None),  # 5
    (-1.141, 0.352, (1.6142, 26)),
    (-1.716, 0.502, None),
    (1.829, 0.806, (1.531, 56)),
    (1.979, 0.092, None),
    (INF, 0.3, (1.523, 58.6)),  # 10
    (INF, 0.795, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8102607B2/example-1")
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

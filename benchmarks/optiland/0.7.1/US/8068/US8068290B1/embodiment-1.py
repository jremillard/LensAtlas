"""US8068290B1/embodiment-1: miniature camera lens, 4 elements, 2.11 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # the stop is 0.201 in front of it, no result depends on that
EPD = 2.11 / 2.07

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    1: (-3.786, -0.0651409, -0.103519, -0.0903164, 0.0148333, -0.736628, -0.0462567, 0.0),
    2: (-0.768324, -0.144468, 0.430231, -1.09933, 1.06731, -0.505227, -0.0201915, 0.0),
    3: (-0.923987, -0.156685, 0.786547, -1.07946, 0.569476, 0.000306102, 0.0, 0.0),
    4: (-9.63443, -0.163852, 0.256736, -0.174749, 0.0377628, 0.0043265, 0.0, 0.0),
    5: (-1.01313, 0.0728523, -0.00256712, 0.068251, -0.0274525, 0.00463246, 0.0, 0.0),
    6: (-0.982862, 0.158887, 0.026767, -0.0276826, 0.0261202, 0.00717889, 0.0, 0.0),
    7: (-1.20843, -0.337887, 0.414175, -0.511989, 0.412055, -0.219307, 0.0699696, -0.0105812),
    8: (-1.05165, -0.836316, 1.36507, -1.83756, 1.72532, -1.10175, 0.466191, -0.124434),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.76418, 0.871, (1.544, 55.9)),  # 1: stop
    (-1.13452, 0.186, None),
    (-0.82588, 0.3, (1.634, 23.8)),
    (-3.9963, 0.035, None),
    (-2.41711, 0.661, (1.53, 55.8)),  # 5
    (-0.82327, 0.035, None),
    (0.96576, 0.402, (1.53, 55.8)),
    (0.65708, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.187, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8068290B1/embodiment-1")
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

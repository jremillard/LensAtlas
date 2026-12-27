"""US12817152B2/example-8: camera lens, 10 elements, 33.761 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 33.761 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (297.50332, 0.7, (1.48749, 70.32)),  # 1
    (151.96754, 1.0, None),
    (-31.31421, 0.735, (1.6727, 32.18)),
    (59.86854, 2.0, (1.883, 39.22)),
    (-39.30896, 0.75, None),  # 5
    (INF, 6.314, None),  # 6: stop
    (18.01723, 3.409, (1.883, 39.22)),
    (-55.9863, 0.635, (1.62588, 35.72)),
    (16.9615, 4.39, None),
    (-9.09622, 0.831, (1.80301, 25.53)),  # 10
    (-14.70004, 0.363, None),
    (-339.33868, 6.21, (1.72188, 56.63)),
    (-16.27352, 0.1, None),
    (-1163.2265, 2.5, (1.43599, 67.48)),
    (-171.46525, 13.21, None),  # 15
    (-24.99979, 1.0, (1.90714, 33.1)),
    (-114.71453, 0.1, None),
    (280.7744, 5.0, (1.883, 39.22)),
    (-90.75729, 6.642, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    10: (0.0, 5.6320957e-04, -2.0452826e-06, 7.1309391e-09, 3.7223342e-10, -1.5588048e-12, 7.2333023e-14, -2.3240405e-15, 2.2905827e-17),
    11: (-1.15872803, 4.1884206e-04, -2.788807e-06, 1.53515e-08, 2.7673803e-11, -1.1360137e-12, -1.4226319e-15, 9.9767526e-17, -3.4177677e-19),
    14: (0.0, -6.6148475e-05, 7.1790965e-07, -1.1502209e-09, -1.5690492e-12, -1.4288534e-15, 0.0, 0.0, 0.0),
    15: (0.0, -2.6367795e-05, 3.2129851e-07, -1.9400933e-10, 8.3615932e-13, -1.0051007e-14, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12817152B2/example-8")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

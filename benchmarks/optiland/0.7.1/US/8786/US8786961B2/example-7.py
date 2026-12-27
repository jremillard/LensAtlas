"""US8786961B2/example-7: miniature camera lens, 6 elements, 5.21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (2.797, 0.79, (1.5447, 56.2)),
    (-36.787, 0.08, None),
    (2.659, 0.3, (1.632, 23.4)),
    (1.72, 0.62, None),  # 5
    (9.377, 0.28, (1.632, 23.4)),
    (5.646, 0.27, None),
    (8.112, 0.84, (1.5447, 56.2)),
    (4.384, 0.17, None),
    (13.225, 0.92, (1.5447, 56.2)),  # 10
    (-1.112, 0.1, None),
    (3.666, 0.43, (1.5447, 56.2)),
    (0.896, 0.9, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 1.007936, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.32031, 2.1931e-03, -8.5024e-04, -1.5149e-03, 1.2539e-03, -6.237e-04, 0.0, 0.0),
    3: (-15.712, -1.4633e-02, 1.9738e-02, -1.7361e-02, 5.4856e-03, -8.7755e-04, 0.0, 0.0),
    4: (-10.083, -1.8935e-02, 1.3987e-02, -1.1393e-02, 2.2299e-03, 7.7526e-05, 0.0, 0.0),
    5: (-4.1479, 5.2794e-03, 1.3267e-03, -2.6069e-03, 1.1362e-04, 3.7123e-05, 0.0, 0.0),
    6: (-19.597, -3.0462e-02, -3.1842e-03, -7.8711e-04, 1.3449e-03, -7.6426e-05, 0.0, 0.0),
    7: (-17.362, -2.6732e-02, -4.1118e-03, 1.8139e-03, -1.7611e-04, 2.9369e-04, 0.0, 0.0),
    8: (-30.0, -2.6324e-02, 5.1254e-03, -2.0517e-04, 1.0001e-04, -1.7123e-05, 0.0, 0.0),
    9: (-21.621, -1.9178e-02, -1.8855e-03, -7.0819e-04, 1.1499e-05, 2.0357e-05, 0.0, 0.0),
    10: (30.0, -4.5519e-03, -3.6707e-03, -3.4115e-04, 8.099e-06, 9.841e-06, 0.0, 0.0),
    11: (-5.5296, -2.8693e-02, 1.1687e-02, -2.1557e-03, 4.846e-04, -5.2305e-05, -1.5443e-06, 3.7189e-07),
    12: (-10.487, -5.6451e-02, 8.1336e-03, -4.872e-04, 2.7141e-06, 5.0363e-06, -4.3964e-07, 0.0),
    13: (-5.068, -3.7386e-02, 5.9974e-03, -7.292e-04, 4.5597e-05, -1.2092e-06, 1.0773e-08, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8786961B2/example-7")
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

"""US8786961B2/example-3: miniature camera lens, 6 elements, 4.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 4.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (3.111, 0.71, (1.5447, 56.2)),
    (1690.558, 0.0, None),
    (INF, 0.12, None),  # 4: stop
    (2.938, 0.3, (1.632, 23.4)),  # 5
    (1.995, 0.55, None),
    (9.199, 0.3, (1.632, 23.4)),
    (2.779, 0.05, None),
    (2.277, 0.83, (1.5447, 56.2)),
    (5.061, 0.34, None),  # 10
    (19.273, 1.29, (1.5447, 56.2)),
    (-1.205, 0.23, None),
    (7.65, 0.5, (1.5447, 56.2)),
    (1.029, 0.9, None),
    (INF, 0.15, (1.5163, 64.1)),  # 15
    (INF, 0.506956, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.5527, -3.9988e-05, -1.2388e-05, -3.4779e-03, 2.2907e-03, -9.2168e-04, 0.0, 0.0),
    3: (-50.0, -3.266e-02, 4.7584e-02, -4.6232e-02, 2.0627e-02, -4.2392e-03, 0.0, 0.0),
    5: (-15.669, -1.9361e-02, 3.2629e-02, -2.7174e-02, 9.55e-03, -1.7348e-03, 0.0, 0.0),
    6: (-5.9448, -1.8891e-03, 7.2199e-03, -5.7825e-03, 3.6422e-05, -4.0598e-04, 0.0, 0.0),
    7: (14.616, -4.589e-02, 6.3222e-04, -8.222e-03, 2.0807e-04, 5.1658e-04, 0.0, 0.0),
    8: (-46.423, -1.36e-02, -7.0241e-03, 1.1429e-03, -1.184e-03, 5.6765e-04, 0.0, 0.0),
    9: (-29.243, -1.5318e-02, 4.8632e-03, -4.1812e-05, -1.2868e-04, 3.2209e-06, 0.0, 0.0),
    10: (-50.0, -2.5839e-02, -2.8947e-04, -1.5505e-04, 2.4614e-05, 1.5486e-05, 0.0, 0.0),
    11: (49.127, -2.6044e-02, 1.8311e-03, -7.3738e-05, 3.6435e-05, 2.266e-06, 0.0, 0.0),
    12: (-4.3517, -4.1554e-02, 1.6849e-02, -6.346e-03, 1.9951e-03, -2.2696e-04, -7.6649e-06, 2.0251e-06),
    13: (-21.085, -6.339e-02, 1.5213e-02, -1.7751e-03, -8.05e-06, 2.79e-05, -2.2696e-06, 0.0),
    14: (-4.6057, -3.8373e-02, 1.0214e-02, -1.858e-03, 1.9349e-04, -1.0431e-05, 2.1719e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8786961B2/example-3")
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

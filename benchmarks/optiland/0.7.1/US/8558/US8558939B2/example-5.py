"""US8558939B2/example-5: miniature camera lens, 3 elements, 3.68 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2  # not given in the patent
EPD = 3.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1
    (INF, -0.23, None),  # 2: stop
    (1.103, 0.78, (1.5691, 71.3)),
    (1.907, 0.52, None),
    (-20.461, 0.35, (1.8136, 25.7)),  # 5
    (-46.751, 0.54, None),
    (4.723, 0.68, (1.5831, 59.4)),
    (2.568, 0.18, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.1, None),  # 10
    (INF, 0.5, (1.4714, 65.2)),
    (INF, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.21269, 2.5354e-02, 5.1217e-02, -5.9367e-02, 1.6671e-01, -5.4421e-02, -5.0297e-02, 0.0),
    4: (5.3183, 3.8866e-02, -1.6114e-01, 5.5595e-01, 1.5889e-02, -3.3486e+00, 6.0251e+00, 0.0),
    5: (22.604, -1.3724e-01, 1.0528e-01, -3.022e-01, 7.5871e-02, -8.2806e-01, 2.2983e+00, -1.9669e+00),
    6: (-20.092, -1.0906e-01, 9.8257e-02, -6.1897e-02, -3.6697e-02, -1.0376e-03, 9.2352e-02, -5.1148e-02),
    7: (-28.171, -1.7472e-01, 4.0236e-02, 1.9907e-03, 2.6041e-03, -2.6347e-04, -5.3847e-04, 9.3487e-05),
    8: (-7.2818, -1.0993e-01, 2.6273e-02, -1.1106e-02, 2.1326e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8558939B2/example-5")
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

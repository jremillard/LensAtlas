"""US9709775B2/example-3: miniature camera lens, 6 elements, 3.141 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.141 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.129, None),  # 1: stop
    (1.48833, 0.487, (1.54492, 55.89)),
    (4.94686, 0.23, None),
    (9.48752, 0.262, (1.63351, 23.63)),
    (2.22265, 0.1, None),  # 5
    (2.7336, 0.394, (1.54492, 55.89)),
    (10.3223, 0.242, None),
    (-5.56426, 0.412, (1.54492, 55.89)),
    (-0.93148, 0.1, None),
    (-2.56865, 0.416, (1.63351, 23.63)),  # 10
    (-2.77281, 0.1, None),
    (3.50256, 0.277, (1.54492, 55.89)),
    (0.76788, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.482, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-1.68257158, -3.2195554e-02, 2.3384061e-01, -5.4227796e-01, 1.3543725e+00, -3.0713466e+00, 4.5793308e+00, -3.3716337e+00, 6.9025474e-01),
    3: (4.9306869, 2.3646292e-02, -3.910422e-01, 1.1377927e+00, -2.3349203e+00, 1.4698015e+00, 1.0524741e+00, -2.0412804e+00, 5.6396366e-01),
    4: (2.1860734, 2.7303158e-02, -7.0830188e-01, 1.4777689e+00, -4.2624399e+00, 7.0274707e+00, -6.0825041e+00, 5.8602734e-01, 1.762868e+00),
    5: (-44.464563, 4.0796052e-02, -3.5465782e-01, 2.2656166e+00, -8.2905427e+00, 1.542208e+01, -1.6200867e+01, 8.8596831e+00, -1.8202624e+00),
    6: (-17.381588, -7.8345386e-02, 3.290795e-01, -1.0921537e+00, 1.8087664e+00, -3.5178441e-01, -2.437671e+00, 2.6430564e+00, -8.7318318e-01),
    7: (-26.488489, -1.773106e-01, 1.2865579e+00, -7.0576993e+00, 2.128361e+01, -3.8378604e+01, 4.0864589e+01, -2.3807256e+01, 5.8592451e+00),
    8: (-38.260327, 2.2423059e-02, -4.1302562e-01, 6.9698079e-01, -2.2257419e-01, -8.2435076e-02, -1.1584125e-01, 1.6163226e-02, 3.7500877e-02),
    9: (-3.5839109, -1.413747e-01, 1.6266491e-01, -5.4998574e-01, 2.077071e+00, -3.4241627e+00, 3.5039619e+00, -2.0282701e+00, 4.7225907e-01),
    10: (-6.983068, -1.1335939e-01, 2.8060636e-01, 2.9339088e-02, -2.6905658e-01, -5.5886652e-02, 1.2845378e-01, 5.8728703e-02, -4.8419546e-02),
    11: (-51.000009, -1.1519417e-01, 4.1546693e-02, 1.6553685e-02, -1.5400149e-02, -7.5137309e-03, 1.0760256e-02, -7.8008349e-04, -7.3709948e-04),
    12: (-12.486844, -3.1337462e-01, -2.4526984e-01, 4.2310236e-01, -8.3722667e-02, -7.2547268e-02, 3.7571279e-02, -5.2873743e-03, 8.7599241e-07),
    13: (-5.0612259, -1.6337009e-01, -8.5663178e-02, 2.2641286e-01, -1.348963e-01, 1.2709219e-02, 1.8553809e-02, -8.3894149e-03, 1.1958322e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709775B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))

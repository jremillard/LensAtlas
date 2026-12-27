"""US8427569B2/example-9: miniature camera lens, 5 elements, 5.14 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.14 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.741, 0.91, (1.5447, 56.2)),  # 1
    (-15.045, 0.02, None),
    (INF, 0.07, None),  # 3: stop
    (47.638, 0.3, (1.632, 23.4)),
    (2.776, 0.51, None),  # 5
    (-7.76, 0.49, (1.632, 23.4)),
    (-5.471, 0.52, None),
    (-3.544, 0.87, (1.5447, 56.2)),
    (-1.465, 0.44, None),
    (-2.939, 0.45, (1.5447, 56.2)),  # 10
    (3.241, 0.6, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.380602, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.056578, -3.8384e-03, -2.4813e-03, -2.6675e-03, 5.6963e-05, 4.584e-04, -9.606e-04),
    2: (-30.0, 8.392e-03, 3.4618e-03, 1.9778e-04, -6.1346e-03, -8.6245e-03, 6.8234e-03),
    4: (-30.01, 9.2225e-03, 4.5646e-02, -2.8388e-02, 9.2717e-03, -2.8557e-03, -1.2337e-03),
    5: (-1.8989, 2.416e-02, 6.2322e-02, -4.2455e-02, 5.2383e-02, -1.3455e-02, -6.436e-04),
    6: (10.151, -4.6549e-02, -2.1802e-02, 3.8611e-02, -9.2703e-03, -3.1188e-02, 2.2473e-02),
    7: (3.2195, -2.8557e-02, 5.8197e-03, 1.3286e-03, -6.1585e-04, 3.0164e-04, -4.6265e-05),
    8: (1.1099, -3.1386e-02, 1.4448e-02, -3.4807e-03, -3.3301e-04, 2.5191e-04, -2.9777e-06),
    9: (-2.8409, -3.903e-02, 1.196e-02, -1.7698e-03, 2.9007e-04, -2.9318e-05, 1.1551e-06),
    10: (-1.6643, -2.8402e-02, 1.0087e-02, -4.5069e-04, -1.6285e-04, 2.5189e-05, -1.105e-06),
    11: (-23.016, -3.4067e-02, 5.1715e-03, -6.7018e-04, 6.051e-05, -4.9001e-06, 2.4886e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427569B2/example-9")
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

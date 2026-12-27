"""US8867150B2/example-1: miniature camera lens, 5 elements, 3.77 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.77 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.138, 0.63, (1.5447, 56.2)),  # 1
    (-8.816, 0.0, None),
    (INF, 0.09, None),  # 3: stop
    (3.378, 0.3, (1.632, 23.4)),
    (1.519, 0.36, None),  # 5
    (5.455, 0.55, (1.5447, 56.2)),
    (16.129, 0.39, None),
    (-5.461, 0.74, (1.5447, 56.2)),
    (-1.097, 0.05, None),
    (18.556, 0.74, (1.5447, 56.2)),  # 10
    (1.126, 0.7, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.296334, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.28388, -1.1429e-02, 5.8394e-03, -3.0635e-02, 2.5844e-02, -1.1762e-02, -2.489e-03),
    2: (29.247, -2.4343e-02, 1.654e-01, -3.5209e-01, 3.842e-01, -2.6046e-01, 7.7919e-02),
    4: (-29.353, -5.8267e-02, 2.7269e-01, -3.9392e-01, 2.2595e-01, -4.2192e-02, -5.1043e-04),
    5: (-5.5718, -7.1904e-03, 1.558e-01, -1.4089e-01, 2.8229e-02, -3.2553e-02, 3.8484e-02),
    6: (22.272, -1.0217e-01, -1.3167e-02, 9.97e-02, -1.4042e-01, 1.2255e-01, -5.0937e-02),
    7: (-95.653, -6.1924e-02, 1.3566e-02, -3.5274e-02, 2.0141e-02, 6.4892e-03, -3.1555e-03),
    8: (10.552, 1.495e-02, 8.2129e-03, -1.2281e-02, -2.6695e-03, 4.4153e-03, -6.8681e-04),
    9: (-3.9323, -7.0567e-02, 4.9341e-02, -4.2386e-03, -2.0788e-05, -9.1338e-04, 1.8678e-04),
    10: (7.9799, -1.1271e-01, 3.5926e-02, -8.1251e-04, -1.2071e-03, 1.8687e-04, -8.0839e-06),
    11: (-6.0657, -6.2302e-02, 1.8921e-02, -4.4435e-03, 5.3983e-04, -2.3945e-05, -6.1553e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8867150B2/example-1")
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

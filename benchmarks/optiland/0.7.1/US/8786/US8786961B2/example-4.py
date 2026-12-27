"""US8786961B2/example-4: miniature camera lens, 6 elements, 4.35 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 4.35 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (5.521, 1.02, (1.5447, 56.2)),
    (-8.148, 0.0, None),
    (INF, 0.09, None),  # 4: stop
    (2.748, 0.31, (1.632, 23.4)),  # 5
    (1.835, 0.49, None),
    (8.016, 0.3, (1.632, 23.4)),
    (2.575, 0.05, None),
    (2.108, 0.86, (1.5447, 56.2)),
    (5.111, 0.34, None),  # 10
    (15.383, 1.29, (1.5447, 56.2)),
    (-1.252, 0.31, None),
    (5.562, 0.5, (1.5447, 56.2)),
    (1.068, 0.9, None),
    (INF, 0.15, (1.5163, 64.1)),  # 15
    (INF, 0.490921, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.853, -1.6335e-03, 9.2276e-04, -3.9844e-03, 2.2407e-03, -5.2625e-04, 0.0, 0.0),
    3: (-50.0, -3.1717e-02, 4.6874e-02, -4.6065e-02, 2.1092e-02, -4.3138e-03, 0.0, 0.0),
    5: (-16.563, -1.9297e-02, 3.0719e-02, -2.8695e-02, 9.2443e-03, -1.6473e-03, 0.0, 0.0),
    6: (-6.4813, -9.8109e-03, 4.9764e-03, -5.8013e-03, -8.0442e-05, -4.6162e-04, 0.0, 0.0),
    7: (10.792, -4.746e-02, 7.9463e-04, -8.3587e-03, 1.7422e-04, 6.1547e-04, 0.0, 0.0),
    8: (-37.428, -1.4489e-02, -7.2633e-03, 9.8804e-04, -1.249e-03, 5.3451e-04, 0.0, 0.0),
    9: (-23.882, -1.5022e-02, 4.5824e-03, -7.946e-05, -1.1908e-04, 1.0122e-05, 0.0, 0.0),
    10: (-46.853, -2.7299e-02, -6.3287e-04, -1.9122e-04, 3.35e-05, 2.026e-05, 0.0, 0.0),
    11: (41.808, -2.6425e-02, 1.8815e-03, -7.8733e-05, 3.0782e-05, 5.0967e-07, 0.0, 0.0),
    12: (-4.012, -4.3012e-02, 1.707e-02, -6.3236e-03, 1.9992e-03, -2.2622e-04, -7.6032e-06, 2.0144e-06),
    13: (-9.7036, -6.4042e-02, 1.4734e-02, -1.7843e-03, -6.9839e-06, 2.8243e-05, -2.2391e-06, 0.0),
    14: (-4.1187, -3.9164e-02, 1.0195e-02, -1.8686e-03, 1.9507e-04, -1.0375e-05, 2.0728e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8786961B2/example-4")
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

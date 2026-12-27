"""US8004777B2/example-13: miniature camera lens, 4 elements, 4.18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.18 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.814, 0.811, (1.5305, 55.7)),
    (-4.731, 0.051, None),
    (-65.433, 0.35, (1.583, 30)),
    (1.957, 0.528, None),  # 5
    (-12.634, 0.721, (1.5305, 55.7)),
    (-2.273, 0.889, None),
    (1.649, 0.413, (1.5305, 55.7)),
    (0.917, 0.55, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.404713, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.416787, -4.20004e-03, -1.04883e-02, 3.49395e-03, 5.07477e-03, 0.0),
    3: (-9.68075, 5.38302e-02, 3.28875e-02, -3.64332e-02, 3.05443e-02, 0.0),
    4: (30.0, -2.01285e-02, 5.33428e-02, 1.94122e-02, -1.76511e-02, 0.0),
    5: (-3.90917, -3.16653e-03, 2.55808e-02, 2.25365e-02, -9.17007e-03, 0.0),
    6: (15.547, 8.1975e-03, -4.21175e-03, 1.05535e-02, -8.42634e-03, 2.0734e-03),
    7: (0.0658354, 1.1204e-02, 1.41856e-02, 3.03431e-03, 1.2248e-03, -8.78643e-04),
    8: (-16.4869, -1.5297e-01, 4.81927e-02, -6.40047e-03, 3.88379e-04, -8.60826e-06),
    9: (-5.84554, -7.4157e-02, 1.80952e-02, -3.3514e-03, 3.78695e-04, -1.7994e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8004777B2/example-13")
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

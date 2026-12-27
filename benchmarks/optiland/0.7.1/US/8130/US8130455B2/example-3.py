"""US8130455B2/example-3: miniature camera lens, 4 elements, 3.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.56 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.403, 0.49, (1.5447, 56.2)),
    (20.331, 0.11, None),
    (4.497, 0.37, (1.632, 23.4)),
    (1.748, 0.7, None),  # 5
    (-7.515, 0.7, (1.5447, 56.2)),
    (-1.05, 0.27, None),
    (-4.18, 0.4, (1.5447, 56.2)),
    (1.449, 0.6, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.319517, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.25074, -1.6183e-02, -1.7429e-03, 2.3863e-02, 7.6253e-02, 0.0, 0.0),
    3: (30.0, -5.4859e-02, 1.5353e-01, 2.0628e-01, -2.4294e-02, 0.0, 0.0),
    4: (16.83, -1.2954e-01, 2.1923e-01, -3.4348e-02, 4.337e-01, -5.9055e-01, 0.0),
    5: (-0.89671, 5.6806e-03, 1.1394e-01, -5.6858e-02, 3.6107e-01, -3.2832e-01, 0.0),
    6: (5.3961, -6.8512e-03, 1.2358e-02, -1.8069e-02, 1.2878e-03, 4.6095e-03, 0.0),
    7: (-4.2635, -9.3423e-02, 9.9836e-02, -3.5862e-02, 1.3744e-02, -3.5524e-03, 0.0),
    8: (2.1597, -9.416e-02, 6.6952e-02, -7.2134e-03, -3.9864e-03, 1.3986e-03, -1.4049e-04),
    9: (-12.177, -1.1131e-01, 4.5109e-02, -1.4685e-02, 2.8257e-03, -3.1266e-04, 1.7147e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8130455B2/example-3")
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

"""US9116325B2/example-5: miniature camera lens, 5 elements, 3.26 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.26 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (1.584, 0.46, (1.5447, 56.2)),
    (-26.6, 0.09, None),
    (2.584, 0.23, (1.6347, 23.9)),
    (1.171, 0.29, None),  # 5
    (3.877, 0.46, (1.5447, 56.2)),
    (-100.0, 0.42, None),
    (-2.441, 0.55, (1.5447, 56.2)),
    (-0.854, 0.16, None),
    (-100.0, 0.52, (1.5447, 56.2)),  # 10
    (1.037, 0.55, None),
    (INF, 0.11, (1.5163, 64.1)),
    (INF, 0.298399, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.4626, 4.5262e-03, -2.3344e-02, 9.4489e-02, -1.6927e-02, 0.0),
    3: (28.218, 5.9211e-02, 3.309e-02, 1.1297e-01, 0.0, 0.0),
    4: (-22.401, -7.5719e-02, 1.7672e-01, -9.0738e-02, 0.0, 0.0),
    5: (-2.8112, -1.3406e-01, 3.8027e-01, -3.8075e-01, 1.6039e-01, 0.0),
    6: (7.6546, -3.5377e-02, -3.9113e-02, 8.8318e-02, -3.0666e-02, 0.0),
    7: (-30.0, 7.3346e-03, -1.9396e-02, -4.2205e-02, 2.4064e-02, 2.3689e-02),
    8: (-29.729, -1.9297e-01, 3.0092e-01, -2.1363e-01, 4.0735e-02, 7.0424e-03),
    9: (-4.0894, -2.0443e-01, 2.2485e-01, -5.7643e-02, 0.0, 0.0),
    10: (30.0, -1.2286e-01, 6.0396e-02, -1.041e-02, 5.6099e-04, 0.0),
    11: (-7.6986, -7.9815e-02, 2.2668e-02, -4.8968e-03, 4.1456e-04, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9116325B2/example-5")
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

"""US9019634B2/example-16: camera lens, 6 elements, 0.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.99 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.1124, 1.6501, (1.883, 40.8)),  # 1
    (4.0933, 2.99994, None),
    (33.6358, 1.09016, (1.5339, 55.9)),
    (1.4401, 1.3856, None),
    (-21.7237, 1.87072, (1.6335, 23.6)),  # 5
    (-4.5851, 0.92811, None),
    (INF, 0.22003, None),  # 7: stop
    (3.7852, 2.39072, (1.6779, 55.3)),
    (-3.7298, 0.43934, None),
    (-2.986, 0.69063, (1.9229, 18.9)),  # 10
    (11.7354, 0.16466, None),
    (3.2575, 1.88242, (1.5339, 55.9)),
    (-1.8817, 2.12592, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.07249, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 1.1302555e-03, -5.3976596e-04, -6.2349115e-04, -1.1101261e-04, 2.3248838e-04, -7.5861402e-05),
    4: (-1.0, -1.0522044e-02, -1.2126094e-03, 1.1514267e-03, 3.6998641e-03, 8.0245799e-04, -4.5300885e-04),
    5: (-1.0, -7.4230886e-04, -2.7882029e-03, 6.3302767e-04, 1.3127481e-03, 6.2489482e-04, -3.0902174e-05),
    6: (-1.0, -1.0109178e-02, 6.1935181e-03, 7.5235935e-04, -1.2664325e-03, -8.2892812e-04, 5.5270229e-04),
    12: (-1.0, -4.8769728e-03, -4.8948942e-03, 5.6024397e-04, 1.3410211e-03, 5.9856313e-04, -1.2329356e-04),
    13: (-1.0, 1.0047645e-02, 1.3538766e-02, 2.5457521e-03, 4.2529876e-05, 1.0296145e-04, 4.4379556e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9019634B2/example-16")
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

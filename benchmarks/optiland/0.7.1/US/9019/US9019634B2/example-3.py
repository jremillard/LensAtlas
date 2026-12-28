"""US9019634B2/example-3: camera lens, 6 elements, 1.26 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.26 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.7039, 1.23161, (1.883, 40.8)),  # 1
    (4.8927, 3.64353, None),
    (-24.3483, 0.89999, (1.5339, 55.9)),
    (1.8993, 2.8158, None),
    (-670.4895, 2.57933, (1.614, 25.5)),  # 5
    (-5.5631, 1.15501, None),
    (INF, 0.39756, None),  # 7: stop
    (4.8908, 3.15, (1.6228, 57.1)),
    (-4.8689, 0.58713, None),
    (-3.8315, 0.74999, (1.9229, 18.9)),  # 10
    (18.8948, 0.39375, None),
    (4.0281, 1.83749, (1.5339, 55.9)),
    (-3.1365, 0.75, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 2.1107, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 9.1257393e-05, -7.7836115e-04, -2.7070206e-04, -6.9600813e-05, 2.054583e-05, 1.9019799e-06),
    4: (-1.0, -1.3310763e-03, 4.0606486e-03, 8.3034812e-04, 4.6466358e-04, -2.2646755e-05, -2.989841e-05),
    5: (-1.0, 1.2157838e-04, -1.9606748e-04, 5.7509224e-04, 4.967897e-04, 1.346721e-04, -5.774273e-05),
    6: (-1.0, -6.1820599e-04, 2.1029239e-04, 2.2294058e-04, 9.0450911e-05, 6.2226563e-05, -6.2468217e-06),
    12: (-1.0, -5.0590132e-03, -2.0515757e-03, 1.5974456e-04, 3.2090727e-04, 1.4895527e-04, -7.0816505e-06),
    13: (-1.0, -1.5087804e-03, 4.4889384e-03, 1.0901659e-03, 1.859138e-04, 3.5366868e-05, 2.4235106e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9019634B2/example-3")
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

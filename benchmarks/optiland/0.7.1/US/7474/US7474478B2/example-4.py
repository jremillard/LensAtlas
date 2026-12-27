"""US7474478B2/example-4: miniature camera lens, 4 elements, 4.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.306, 0.94, (1.5318, 56)),  # 1: stop
    (-3.935, 0.11, None),
    (-10.405, 0.6, (1.583, 30)),
    (1.949, 0.71, None),
    (24.384, 1.33, (1.58913, 61.2)),  # 5
    (-1.638, 0.1, None),
    (6.823, 0.75, (1.5318, 56)),
    (1.361, 0.6, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.791644, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.199988, -6.48741e-04, 1.53743e-03, -1.692e-03, 0.0, 0.0, 0.0),
    2: (-17.6347, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (13.8922, -3.43784e-02, 9.99487e-03, -2.55895e-05, 0.0, 0.0, 0.0),
    4: (-4.72869, 4.96889e-03, 4.56676e-03, 1.11161e-03, 0.0, 0.0, 0.0),
    5: (-38.3585, 1.97972e-02, -3.32695e-03, 2.19949e-04, 0.0, 0.0, 0.0),
    6: (-5.57146, -2.80667e-02, 1.65544e-02, -1.15439e-03, -2.40965e-04, 2.77508e-05, 0.0),
    7: (-50.0, -5.41726e-02, 1.68951e-02, -1.75865e-03, 5.87354e-05, 8.86792e-07, 0.0),
    8: (-6.08227, -4.18467e-02, 9.09918e-03, -1.52774e-03, 1.63764e-04, -5.94103e-06, -9.54291e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7474478B2/example-4")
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

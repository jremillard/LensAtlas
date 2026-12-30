"""Zoom lens, 7 elements, 5.033 to 28.78 mm, f/3.45 to 6.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (21.38, 6.051, 3.077),
    2: (3.223, 18.94, 2.921),
    3: (0.3, 29.224, 4.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-372.8928, -1.4945826e-05, 2.9255894e-06, -4.2898424e-08, -2.8073063e-10, 6.5706444e-12, 4.6730833e-15, 1.1921464e-16),
    2: (0.02221197, -0.00015791223, -5.2545975e-06, 3.7082278e-07, -1.7539774e-08, 1.3271629e-10, 1.6684308e-12, -6.6473219e-14),
    5: (0.3854655, -0.0003820942, 5.0598402e-07, 1.8219305e-07, -5.9434353e-08, -5.8087949e-10, 6.9393231e-10, -3.504407e-11),
    6: (129.9844, -0.00046802677, 1.1075687e-05, -5.5376959e-07, -4.9126047e-08, 3.0430274e-09, 3.5814826e-10, -3.3612306e-11),
    10: (-5673.337, -0.0016357099, 0.0001708832, -3.2200392e-06, 1.2349572e-07, 1.4236873e-07, 1.9537233e-08, -3.0743549e-09),
    11: (-1.642425, -0.00053388651, 1.7964967e-05, -5.8194269e-06, 2.6425244e-06, 4.9296363e-08, -2.215772e-08, 6.8878413e-10),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-125.0187, 0.7, 1.821),  # 1
        (6.560378, 1.756, None),
        (9.652, 2.396, 1.847),
        (19.269, d4, None),
        (9.281855, 1.295, 1.801),  # 5
        (46.52185, 0.1, None),
        (6.521, 1.164, 1.741),
        (14.319, 1.09, 1.847),
        (4.934, 1.015, None),
        (-86.41501, 0.893, 1.531),  # 10
        (-10.28002, 0.5, None),
        (INF, d12, None),
        (-67.317, 0.95, 1.773),
        (-21.019, d14, None),
        (INF, 0.3, 1.52),  # 15
        (INF, 0.3, None),
        (INF, 0.5, 1.52),
        (INF, 0.4, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8570664B2/table-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

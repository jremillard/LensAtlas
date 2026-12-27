"""US7411746B2/table-7: camera lens, 9 elements, 21.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.147, 2.8, (1.6968, 55.5)),  # 1: stop
    (103.268, 0.1, None),
    (21.829, 1.1, (1.83399, 42.3)),
    (8.521, 7.22, None),
    (36.638, 1.14, (1.77617, 48.6)),  # 5
    (8.104, 6.0, (1.70992, 29)),
    (2239.858, 4.17, None),
    (-19.436, 2.7, (1.72916, 54.7)),
    (-8.327, 1.0, (1.72822, 27.4)),
    (INF, 2.3, (1.69513, 54.4)),  # 10
    (-21.099, 0.1, None),
    (-66.857, 0.1, (1.52972, 42.7)),
    (-57.062, 2.59, (1.7725, 49.6)),
    (-15.214, 36.699072, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.195e-05, -1.0897e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7411746B2/table-7")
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

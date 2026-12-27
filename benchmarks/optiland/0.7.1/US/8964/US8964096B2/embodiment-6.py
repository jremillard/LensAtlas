"""US8964096B2/embodiment-6: camera lens, 8 elements, 50.5 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 50.5 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.219, 5.995, (1.78542, 47.9)),  # 1
    (507.56, 0.5, None),
    (25.36, 4.222, (1.743972, 44.8)),
    (36.253, 2.021, None),
    (62.808, 2.0, (1.620212, 36.3)),  # 5
    (16.916, 9.3, None),
    (INF, 7.7, None),  # 7: stop
    (-18.8, 2.505, (1.805181, 25.4)),
    (491.055, 6.156, (1.83481, 42.7)),
    (-33.024, 0.5, None),  # 10
    (-249.48, 5.969, (1.744331, 43.9)),
    (-34.996, 0.5, None),
    (96.43, 1.96, (1.70688, 29.8)),
    (49.849, 1.007, None),
    (63.547, 4.857, (1.743972, 44.8)),  # 15
    (-104.53, 33.469179, None),
]

ASPHERES = {  # surface: K, A4, A6
    16: (-1.0, 3.4e-07, -6.46e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964096B2/embodiment-6")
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

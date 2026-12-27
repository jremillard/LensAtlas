"""US8964096B2/embodiment-5: camera lens, 8 elements, 48.6 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 48.6 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.255, 6.852, (1.7725, 49.6)),  # 1
    (1172.735, 0.2, None),
    (31.831, 5.0, (1.910822, 35.2)),
    (42.789, 2.348, None),
    (82.956, 1.3, (1.62004, 36.3)),  # 5
    (21.75, 14.256, None),
    (INF, 7.0, None),  # 7: stop
    (-22.334, 3.213, (1.761818, 26.6)),
    (500.0, 5.816, (1.834805, 42.7)),
    (-35.431, 0.1, None),  # 10
    (45.958, 7.831, (1.834805, 42.7)),
    (-48.332, 1.924, (1.62588, 35.7)),
    (34.937, 2.179, None),
    (80.52, 5.428, (1.8042, 46.5)),
    (-58.021, 37.023877, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 3.06e-06, -2.98e-10, 3.34e-12, 3.01e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964096B2/embodiment-5")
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

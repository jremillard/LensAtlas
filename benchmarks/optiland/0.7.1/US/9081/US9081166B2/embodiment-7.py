"""US9081166B2/embodiment-7: camera lens, 11 elements, 1 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 1.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.9369, 0.1314, (1.8042, 46.5)),  # 1
    (-12.1941, 0.0217, None),
    (4.069, 0.0261, (1.5927, 35.4)),
    (1.5139, 0.0725, None),
    (-4.7753, 0.0261, (1.6727, 32.2)),  # 5
    (0.5213, 0.156, (1.80139, 45.4)),
    (-22.4195, 0.0239, None),
    (INF, 0.0456, None),  # 8: stop
    (-4.3074, 0.0261, (1.48749, 70.4)),
    (0.6309, 0.2434, None),  # 10
    (0.723, 0.0962, (1.58913, 61.3)),
    (-4.5629, 0.0435, None),
    (-2.4077, 0.0261, (1.69895, 30)),
    (0.658, 0.095, None),
    (-188.7289, 0.0569, (2.001, 29.1)),  # 15
    (-1.065, 0.0043, None),
    (0.9587, 0.1364, (2.001, 29.1)),
    (-0.5568, 0.0261, (1.76182, 26.6)),
    (0.337, 0.0933, (1.8042, 46.5)),
    (0.7591, 0.388373, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.66046e-01, -7.5628e-01, 2.19401e+00, 0.0),
    11: (0.0, 3.78057e-01, -5.34753e-01, 0.0, 0.0),
    12: (0.0, 8.69077e-01, -1.13311e+00, 5.25258e+00, -3.60363e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9081166B2/embodiment-7")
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

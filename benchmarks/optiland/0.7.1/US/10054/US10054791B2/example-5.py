"""US10054791B2/example-5: wide-angle lens, 6 elements, 3.343 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.343 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.3673, 1.0199, (1.6935, 53.2)),  # 1
    (3.1247, 2.1266, None),
    (-19.7727, 1.9732, (1.8061, 40.93)),
    (-9.0515, 1.6799, None),
    (INF, 0.2524, None),  # 5: stop
    (45.371, 0.9487, (1.84666, 23.78)),
    (12.3515, 1.7098, None),
    (12.9401, 2.0401, (1.8061, 40.93)),
    (-7.7675, 0.1549, None),
    (8.4761, 3.3422, (1.61881, 63.85)),  # 10
    (-5.0533, 0.2997, None),
    (-4.2261, 0.7999, (1.95906, 17.47)),
    (-17.0894, 4.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (3.9934146, -2.011117e-04, -1.1266814e-04, 3.434522e-05, -2.4796008e-06, -1.2073443e-07, 3.7833736e-08),
    4: (-3.5862638, -1.8820563e-04, 3.1690949e-05, 8.8245332e-06, -6.8754544e-07, -3.3955914e-07, 1.0008518e-07),
    8: (-3.8404148, 3.0012683e-04, -9.0452106e-05, -1.0920471e-06, -1.2564167e-06, -7.9045891e-08, -5.6169679e-08),
    9: (-1.11058901, -9.2440788e-05, -6.1338505e-05, -2.0351419e-07, -7.6947124e-07, -1.748542e-08, -9.8143615e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10054791B2/example-5")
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

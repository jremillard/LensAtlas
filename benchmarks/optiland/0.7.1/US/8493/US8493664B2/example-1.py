"""US8493664B2/example-1: camera lens, 12 elements, 54.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 54.9 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-6.0082, 6.4281e-05, -1.6254e-07, 6.1166e-10, -9.1348e-13),
    8: (0.941, -3.1736e-05, -1.3458e-07, 1.7985e-10, -4.4729e-12),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.6481, 1.2235, (1.834, 37.17)),  # 1
    (23.7149, 3.0444, None),
    (55.1154, 2.3, (1.6779, 55.43)),
    (154.6254, 0.0943, None),
    (50.0781, 2.7389, (1.834807, 42.71)),  # 5
    (-176.5486, 2.50446, None),
    (106.1229, 1.1868, (1.51612, 64.03)),
    (19.4713, 4.93, None),
    (-25.125, 1.7346, (1.62004, 36.3)),
    (37.9551, 5.8886, (1.883, 40.77)),  # 10
    (-30.3977, 10.38771, None),
    (INF, 21.88818, None),  # 12: stop
    (316.1763, 2.9215, (1.49782, 82.56)),
    (-42.6285, 0.0456, None),
    (55.182, 4.3365, (1.603, 65.47)),  # 15
    (-38.7234, 1.0955, (1.84666, 23.78)),
    (-139.0482, 3.51915, None),
    (155.9225, 1.0955, (1.80518, 25.43)),
    (28.9155, 1.552, None),
    (68.4642, 1.1868, (1.801, 34.96)),  # 20
    (17.8157, 5.6603, (1.84666, 23.78)),
    (126.0536, 36.33, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8493664B2/example-1")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

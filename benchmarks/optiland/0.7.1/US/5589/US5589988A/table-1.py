"""US5589988A/table-1: camera lens, 8 elements, 35.7 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 35.7 / 1.4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    12: (0.3693900000000001, -1.098501e-05, 1.722887e-08, -6.410003e-11, 1.343541e-13),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (132.725, 2.0, (1.744, 45.06)),  # 1
    (32.475, 10.3, None),
    (-115.404, 16.0, (1.51823, 58.96)),
    (40.129, 8.0, (1.84042, 43.34)),
    (-107.748, 7.2, None),  # 5
    (39.726, 9.0, (1.84042, 43.34)),
    (-104.146, 3.44, (1.7552, 27.64)),
    (71.207, 5.03, None),
    (INF, 8.3, None),  # 9: stop
    (-30.361, 1.56, (1.86074, 23)),  # 10
    (142.08, 1.3, None),
    (351.791, 10.73, (1.80411, 46.43)),
    (-39.085, 0.23, None),
    (-805.824, 4.8, (1.7481, 52.06)),
    (-41.086, 38.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5589988A/table-1")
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

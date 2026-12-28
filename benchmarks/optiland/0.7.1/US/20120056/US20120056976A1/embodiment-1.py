"""US20120056976A1/embodiment-1: camera lens, 6 elements, 20.263 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 20.263 / 2.86

ASPHERES = {  # surface: conic constant, A4, A6, A8
    11: (-1.0, 3.28982e-05, 9.45759e-08, 5.80525e-09),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.28, 1.3, (1.7433, 49.2)),  # 1
    (7.819, 3.82, None),
    (-22.5, 0.8, (1.51823, 59)),
    (16.2, 2.67, (1.883, 40.8)),
    (-49.03, 2.39, None),  # 5
    (INF, 4.05, None),  # 6: stop
    (24.1, 4.4, (1.8042, 46.5)),
    (-9.6, 1.0, (1.69895, 30.1)),
    (25.17, 1.74, None),
    (-105, 2.74, (1.68997, 53)),  # 10
    (-16.4, 22.539, None),
    (INF, 1.12, (1.5168, 64.2)),
    (INF, 0.5, None),
    (INF, 0.7, (1.5168, 64.2)),
    (INF, 0.46, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20120056976A1/embodiment-1")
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

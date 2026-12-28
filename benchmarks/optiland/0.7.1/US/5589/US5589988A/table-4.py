"""US5589988A/table-4: camera lens, 10 elements, 28.6 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 28.6 / 1.4

ASPHERES = {  # surface: conic constant, A4, A6, A8
    15: (-0.20537000000000005, -8.365531e-06, 0.0, 7.9568e-12),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (103.917, 2.0, (1.84042, 43.3)),  # 1
    (33.072, 7.8, None),
    (96.036, 2.0, (1.84042, 43.34)),
    (43.058, 7.3, None),
    (-350.144, 9.31, (1.5168, 64.12)),  # 5
    (39.746, 20.0, (1.84042, 43.34)),
    (-71.04, 7.0, None),
    (36.861, 7.5, (1.80218, 44.69)),
    (-482.972, 2.0, (1.79504, 28.56)),
    (53.29, 9.68, None),  # 10
    (INF, 8.42, None),  # 11: stop
    (-25.253, 2.0, (1.86074, 23)),
    (550, 6.3, (1.84042, 43.3)),
    (-67.714, 0.6, None),
    (-7898.92, 4.5, (1.77279, 49.44)),  # 15
    (-36.533, 0.2, None),
    (-108.899, 4.5, (1.7481, 52.06)),
    (-41.522, 38.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5589988A/table-4")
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

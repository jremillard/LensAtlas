"""US20140204265A1/embodiment-4: camera lens, 7 elements, 20.42 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 20.42 / 2.89

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -3.8544e-05, -9.2082e-07, 8.5792e-09, -4.6597e-11),
    7: (-0.6857, -0.00053036, 2.5638e-05, 9.0164e-08, -2.5389e-08),
    8: (0.0, -0.00068401, 4.1185e-05, -8.6459e-07, 6.1843e-09),
    11: (-0.9098, -0.00021495, 1.8334e-06, 2.0282e-09, -6.7158e-11),
    12: (0.0, 3.4624e-05, -1.7483e-06, 3.5493e-08, -1.8422e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (100, 0.7, (1.567, 42.84)),  # 1
    (12.91, 0.08, (1.534, 41.71)),
    (11.31, 0.9, None),
    (12.47, 1.62, (1.804, 46.5)),
    (249.73, 1.44, None),  # 5
    (INF, 4.05, None),  # 6: stop
    (-6.02, 0.75, (1.689, 31.16)),
    (-15.92, 0.3, None),
    (-29.58, 3.5, (1.729, 54.67)),
    (-10.66, 0.2, None),  # 10
    (22.1, 3.75, (1.821, 42.71)),
    (-22.8, 1.2, None),
    (-50.87, 0.85, (1.847, 23.78)),
    (35.79, 17.59, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20140204265A1/embodiment-4")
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

"""US6327098B1/embodiment-5: zoom lens, 11 elements, 20.6 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 20.6 / 4

ASPHERES = {  # surface: conic constant, A4, A6, A8
    5: (-1.0, -9.67e-06, -1.87e-08, -8.47e-11),
    20: (0.0, 2.53e-06, -6.23e-09, -2.97e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.9, 1.5, (1.7725, 49.6)),  # 1
    (17.929, 7.3, None),
    (71.7, 1.5, (1.804, 46.6)),
    (24.6, 0.28, (1.53256, 45.9)),
    (19.581, 8.93, None),  # 5
    (37.35, 3.05, (1.84666, 23.8)),
    (84.318, 14.651, None),
    (56.405, 5.0, (1.51742, 52.4)),
    (-23.707, 1.5, (1.804, 46.6)),
    (-59.155, 8.485, None),  # 10
    (INF, 1.7, None),  # 11: stop
    (INF, 2.73, (1.61772, 49.8)),
    (-33.209, 0.1, None),
    (24.406, 5.4, (1.48749, 70.2)),
    (-24.406, 1.5, (1.8061, 40.9)),  # 15
    (135, 8.38, None),
    (46.238, 2.08, (1.84666, 23.8)),
    (21.5, 1.73, None),
    (-139, 3.0, (1.58913, 61.2)),
    (-22.003, 36.91, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6327098B1/embodiment-5")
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

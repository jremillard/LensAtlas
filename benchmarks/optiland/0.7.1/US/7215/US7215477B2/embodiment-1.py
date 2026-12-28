"""US7215477B2/embodiment-1: projection lens, 11 elements, 32 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 32 / 2.3

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    3: (-9.7692, 2.35014e-05, -7.33003e-08, 1.93473e-10, -3.46177e-13, 2.92512e-16),
    4: (-0.410696, -3.57207e-05, 6.9429e-08, -4.78851e-10, 1.20204e-12, -1.48676e-15),
    20: (238.36, -3.13625e-05, -7.54875e-08, 1.12226e-10, -1.35192e-12, 4.05599e-15),
    21: (11.273, -1.81511e-05, -2.83717e-08, -1.03937e-11, -1.14346e-13, 1.24744e-15),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (135.5276, 2.2, (1.603112, 60.6)),  # 1
    (22.20566, 4.82312, None),
    (30.30312, 3.80123, (1.52996, 55.8)),
    (17.5, 9.46981, None),
    (-75.96001, 2.6, (1.48749, 70.2)),  # 5
    (1208.49547, 2.57162, None),
    (77.19455, 4.35235, (1.834, 37.2)),
    (-131.562, 0.92, None),
    (37.35455, 1.9, (1.805181, 25.4)),
    (25.82421, 0.67242, None),  # 10
    (26.73313, 6.26644, (1.696797, 55.5)),
    (-148.75753, 17.874, None),
    (INF, 9.71152, None),  # 13: stop
    (-25.38923, 1.9, (1.834, 37.2)),
    (-2398.36883, 1.25338, None),  # 15
    (-248.59224, 1.9, (1.805181, 25.4)),
    (84.32249, 0.15, None),
    (42.19698, 9.89265, (1.496999, 81.5)),
    (-23.32016, 0.5816, None),
    (-275.04475, 4.9182, (1.52996, 55.8)),  # 20
    (-70.43647, 19.79559, None),
    (49.479, 4.54606, (1.696797, 55.5)),
    (21000, 1.45, None),
    (INF, 29.2, (1.51633, 64.1)),
    (INF, 9.43898, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7215477B2/embodiment-1")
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

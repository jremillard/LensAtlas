"""US7643225B1/embodiment-1: miniature camera lens, 4 elements, 3.67 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # the stop is -0.079 in front of it, no result depends on that
EPD = 3.67 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    1: (-5.13663, 0.153617, -0.127962, 0.108041, -0.339184, 0.145082, 0.16451, 0.196686),
    2: (-1.0, -0.312081, 0.191343, 0.100841, -0.14016, -0.0242513, 0.081993, 0.333814),
    3: (-1.0, -0.316152, 0.363725, -0.111663, 0.242472, 0.0437432, -0.0435646, -0.185699),
    4: (-4.39965, -0.0439472, 0.154627, -0.0592434, 0.0860832, 0.0294293, -0.0023708, -0.0422691),
    5: (4.30199, -0.0460552, -0.0657535, 0.061173, -0.0421537, 0.0, 0.0, 0.0),
    6: (-100.0, -0.0835248, 0.0544434, -0.0252417, -0.00515593, 0.00335439, -0.000392832, 0.0),
    7: (-1.22186, -0.680733, 0.556282, -0.346545, 0.12356, -0.0195882, 0.000825495, 0.0),
    8: (-3.14835, -0.298953, 0.230102, -0.116085, 0.030833, -0.00394254, 0.000190488, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.51538, 0.527, (1.544, 55.9)),  # 1: stop
    (50, 0.073, None),
    (50, 0.58, (1.632, 23.4)),
    (3.4425, 0.684, None),
    (3.8118, 0.599, (1.544, 55.9)),  # 5
    (3.2871, 0.252, None),
    (1.237, 0.556, (1.514, 56.8)),
    (1.0146, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.386, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7643225B1/embodiment-1")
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

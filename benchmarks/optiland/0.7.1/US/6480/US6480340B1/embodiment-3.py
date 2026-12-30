"""Zoom projection lens, 14 elements, 1 to 1.2629 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d18, d27
    1: (0.2958, 0.7116, 0.23395, 0.23772, 0.1228781),
    2: (0.21731, 0.5745, 0.40291, 0.28435, 0.1228858),
    3: (0.15354, 0.41114, 0.52145, 0.39293, 0.1228978),
}


def rows(d6, d12, d15, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (2.9443, 0.22448, 1.5168),  # 1
        (-5.282, 0.0051, None),
        (3.9651, 0.05913, 1.58913),
        (0.8111, 0.36873, None),
        (-1.0965, 0.0473, 1.54072),  # 5
        (2.1377, d6, None),
        (-11.7578, 0.13973, 1.71301),
        (-1.5488, 0.05637, None),
        (1.5644, 0.19334, 1.83482),
        (-3.0713, 0.01208, None),  # 10
        (-2.4476, 0.04533, 1.51823),
        (2.4476, d12, None),
        (4.3519, 0.13067, 1.80401),
        (-1.2464, 0.03942, 1.80519),
        (-3.3133, d15, None),  # 15
        (1.3619, 0.12298, 1.78591),
        (-2.4685, 0.0335, 1.6477),
        (0.8534, d18, None),
        (-0.7258, 0.04139, 1.84667),
        (1.7011, 0.25779, 1.62041),  # 20
        (-1.0055, 0.00591, None),
        (3.5664, 0.18368, 1.84667),
        (-2.0647, 0.03666, None),
        (2.6127, 0.10899, 1.78591),
        (INF, 0.2, None),  # 25
        (INF, 0.84353, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480340B1/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group1"] = None  # this program cannot calculate it
out["f_group2"] = None  # this program cannot calculate it
out["f_group5"] = None  # this program cannot calculate it
print(json.dumps(out))

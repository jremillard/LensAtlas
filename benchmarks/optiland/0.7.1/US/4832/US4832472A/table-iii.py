"""Mapping lens, f = 200 inches, F/15, field 40 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (1396.696343, 67.419652, 1.484939),  # 1
    (1794.309924, 666.373547, None),
    (668.601304, 67.733342, 1.484939),
    (1013.976788, 4.248937, None),
    (729.221325, 31.043855, 1.693272),  # 5
    (541.423022, 578.117437, None),
    (-7966.506292, 68.199813, 1.484939),
    (-1073.304127, 8.466658, 1.693272),
    (-13787.251623, 1.71323, None),
    (INF, 1.713865, None),  # 10
    (-11032.246008, 66.625699, 1.693272),
    (-2054.102978, 67.45163, 1.484939),
    (-2250.97025, 48.690225, None),
    (-2108.047905, 31.413679, 1.693272),
    (-1872.182844, 25.4, None),  # 15
    (-908.679107, 30.168494, 1.484939),
    (-972.293661, 126.697765, None),
    (-842.972025, 40.821407, 1.484939),
    (-728.225518, 4290.733862, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4832472A/table-iii")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

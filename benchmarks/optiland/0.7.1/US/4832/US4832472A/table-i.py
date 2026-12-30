"""Mapping lens, f = 200 inches, F/20, field 60 degrees. Optiland 0.7.1.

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
    (1239.0739, 101.6, 1.484939),  # 1
    (1630.611547, 68.453203, None),
    (725.367993, 197.591324, 1.484939),
    (1056.26855, 4.248937, None),
    (761.841783, 31.043855, 1.693272),  # 5
    (534.971193, 703.749901, None),
    (-4019.481115, 30.324654, 1.484939),
    (-786.079352, 8.466658, 1.693272),
    (-10634.348531, 1.280058, None),
    (INF, 1.713865, None),  # 10
    (-14135.280873, 73.947655, 1.693272),
    (-1626.650315, 78.357044, 1.484939),
    (-2142.885935, 2.526411, None),
    (-2297.03564, 31.413679, 1.693272),
    (-1821.210607, 10.16, None),  # 15
    (-946.747687, 30.168494, 1.484939),
    (-880.035324, 144.528311, None),
    (-730.687921, 40.821407, 1.484939),
    (-672.186413, 4248.70372, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4832472A/table-i")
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

"""Display relay with beam splitter, 6 elements, 51.53 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 148.0337  # of the object

ASPHERES = {  # surface: K
    7: (-0.32785,),
    8: (-47.05851,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-31.0, 2.918646, 1.54739),  # 1
    (75.76519, 5.070955, 1.4559),
    (-44.78, 1.22, None),
    (INF, 3.52, 1.51823),
    (-44.0, 25.0, None),  # 5
    (INF, 25.0, None),
    (23.80855, 14.63066, 1.52501),
    (-162.9895, 4.287965, None),
    (86.85466, 12.09253, 1.7552),
    (14.52471, 10.16369, None),  # 10
    (22.87601, 10.12802, 1.69363),
    (88.22126, 0.637177, None),
    (INF, 18.16126, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12546988B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))

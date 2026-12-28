"""US9625688B2/embodiment-3: camera lens, 10 elements, 34.5 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 34.5 / 2.05
HALF_FIELD = 32.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.195, 2.0, (1.48749, 70.2)),  # 1
    (36.05, 3.76, None),
    (63.886, 4.12, (1.7725, 49.6)),
    (221.701, 11.17, None),
    (-214.904, 1.5, (1.58144, 40.8)),  # 5
    (19.706, 8.54, None),
    (37.566, 4.39, (1.883, 40.8)),
    (-77.437, 4.2, None),
    (-49.84, 3.75, (1.883, 40.8)),
    (-19.588, 1.0, (1.60342, 38)),  # 10
    (202.255, 2.4, None),
    (INF, 2.64, None),  # 12: stop
    (98.946, 1.79, (1.72916, 54.7)),
    (-203.419, 5.7, None),
    (-15.432, 0.95, (1.68893, 31.1)),  # 15
    (-78.954, 4.52, (1.497, 81.5)),
    (-17.33, 0.2, None),
    (-104.072, 3.57, (1.58313, 59.4)),
    (-23.339, 38.29815, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -1.57839e-05, 8.94837e-09, -5.94828e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625688B2/embodiment-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

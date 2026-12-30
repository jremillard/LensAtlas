"""Wide projection television lens with a cooled tube, 103.5 mm F/1.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 933.332  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.5691e-07, -4.0068e-11, 2.1016e-14, -3.7685e-18),
    6: (0.0, 9.5381e-08, -7.3871e-11, 1.228e-14, -3.3177e-18),
    7: (-1.0, -2.2891e-06, 1.2283e-10, 8.423e-14, -2.0592e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (258.591, 11.0, 1.4938),  # 1
    (-383.684, 90.0, None),
    (97.238, 22.0, 1.62286),
    (-114.795, 3.0, None),
    (-88.542, 5.0, 1.59048),  # 5
    (-130.879, 57.5, None),
    (-49.159, 5.0, 1.4938),
    (INF, 5.0, 1.45),
    (INF, 8.0, 1.51872),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4564269A/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))

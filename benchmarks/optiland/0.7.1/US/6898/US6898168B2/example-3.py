"""Blue-laser disc optics with beam expander, NA 0.85, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 1  # not given in the patent
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (-0.699712, 0.0166009, 0.00209051, 0.00157932, 0.000212509, -0.000344184, 1.19417e-05, 5.77745e-05, 4.09189e-05, -2.57292e-05),
    7: (-20.033672, 0.331327, -0.881378, 0.965015, -0.412771, -0.000252257, -1.10756e-10, -1.68921e-11, -2.5303e-12, -3.70376e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.486, 0.8, 1.91409),  # 1
    (14.729, 1.0, None),
    (26.278, 1.2, 1.50717),
    (-7.04, 1.0, None),
    (INF, 0.0, None),  # 5
    (1.225, 2.845, 1.52524),
    (-0.763, 0.292, None),
    (INF, 0.1, 1.61949),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6898168B2/example-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
out["f_obj"] = focal_length(build(ROWS[5:7], first=6))
out["f_neg"] = focal_length(build(ROWS[0:2], first=1))
out["f_pos"] = focal_length(build(ROWS[2:4], first=3))
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))

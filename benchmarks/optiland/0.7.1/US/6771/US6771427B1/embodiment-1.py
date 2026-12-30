"""Wide projector lens with one curved mirror, 14.7 mm, F/2.5, throw 2 m. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.74  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26
    5: (0.439, 1.3862e-06, 3.0821e-10, -1.076e-11, 6.9165e-14, 1.0057e-16, -1.225e-18, -9.645e-22, 9.673e-24, 2.4747e-26, -1.04e-28, -9.141e-33, 1.7644e-34),
    14: (248.749, 7.483e-07, -3.29e-09, 1.5662e-11, -6.246e-14, 1.3482e-16, -1.135e-19, -2.158e-22, 6.7512e-25, -1.246e-28, -3.756e-31, -4.071e-33, 6.5807e-36),
    15: (-7.269, -1.643e-08, 5.1019e-13, -8.415e-18, 3.6849e-23, -1.74e-28, 5.3673e-33, -3.25e-38, 1.3007e-42, 1.1514e-45, -3.611e-51, -1.649e-55, -2.069e-59),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (132.14, 8.8, 1.61272),  # 1
    (-75.09, 0.1, None),
    (60.21, 18.0, 1.61272),
    (-117.38, 1.5, 1.71736),
    (46.92, 50.63, None),  # 5
    (163.32, 1.5, 1.68893),
    (46.29, 12.0, 1.61272),
    (-110.33, 27.71, None),
    (278.19, 12.0, 1.61272),
    (-86.98, 0.1, None),  # 10
    (64.25, 34.19, 1.697),
    (38.97, 15.1, None),
    (-31.77, 3.0, 1.64048),
    (422.41, 280.0, None),
    (401.49, -2000.0, "mirror"),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6771427B1/embodiment-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


out = {}
out["f_first"] = focal_length(build(ROWS[0:14], first=1))
out["f"] = None  # this program cannot calculate it
out["angle_first_3p5"] = None  # this program cannot calculate it
out["angle_last_3p5"] = None  # this program cannot calculate it
out["angle_first_8"] = None  # this program cannot calculate it
out["angle_last_8"] = None  # this program cannot calculate it
out["angle_first_14p17"] = None  # this program cannot calculate it
out["angle_last_14p17"] = None  # this program cannot calculate it
print(json.dumps(out))

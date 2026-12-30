"""Wide-angle lens, 7 elements, 18.67301 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.93  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.0, -3.3649e-10, 1.0673e-12, -4.292e-15, 2.1357e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (122.8593, 4.2282, 1.48749),  # 1
    (-262.3019, 0.1067, None),
    (81.1405, 1.0, 1.62041),
    (20.1059, 36.8394, None),
    (87.8922, 1.7976, 1.62041),  # 5
    (20.0396, 15.0224, None),
    (INF, 2.7889, None),
    (-95.535, 5.1866, 1.62588),
    (-25.2952, 40.615, None),
    (47.4412, 5.9983, 1.48749),  # 10
    (-71.9294, 1.0, None),
    (103.7271, 1.4426, 1.76182),
    (25.6401, 1.6215, None),
    (29.6071, 5.868, 1.51742),
    (-76.4578, 1.7885, None),  # 15
    (1415000.0, 0.0, 1001.0),
    (INF, 2.0, 1.694),
    (INF, 1.2, None),
    (INF, 18.5, 1.51633),
    (INF, 1.0, None),  # 20
    (INF, 50.5, 1.6968),
    (INF, 1.4962, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5923479A/example-6")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:6], first=1))
out["fg2"] = focal_length(build(ROWS[7:22], first=8))
print(json.dumps(out))

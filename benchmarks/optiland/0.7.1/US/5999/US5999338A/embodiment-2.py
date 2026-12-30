"""Camera lens, 6 elements, 4.52 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0006459501, -8.467281e-06, 4.608747e-09, 5.497376e-10),
    2: (0.0, 0.0009173679, -3.583341e-05, 6.4122506e-07, -4.43929e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.5, 1.6966),  # 1
    (-27.695, 1.2, None),
    (-24.797, 0.7, 1.7469),
    (4.5, 1.0, None),
    (15.104, 2.5, 1.85504),  # 5
    (-13.937, 4.4, None),
    (-14.063, 0.7, 1.85504),
    (4.685, 3.4, 1.73742),
    (-6.088, 0.2, None),
    (9.731, 2.5, 1.83929),  # 10
    (-88.565, 2.0, None),
    (INF, 2.3, 1.51825),
    (INF, 2.802711, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999338A/embodiment-2")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[10:-1])
print(json.dumps(out))

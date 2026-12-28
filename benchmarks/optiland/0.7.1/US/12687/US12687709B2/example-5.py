"""US12687709B2/example-5: camera lens, 17 elements, 102.9 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 102.9 / 2.85
HALF_FIELD = 12.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (281.4565, 4.042, (1.8485, 43.79)),  # 1
    (-254.6508, 2.526, None),
    (114.524, 1.2, (1.85451, 25.15)),
    (40.7834, 7.528, (1.59319, 67.9)),
    (-338.1593, 0.2, None),  # 5
    (42.8169, 3.939, (1.59319, 67.9)),
    (155.8083, 3.0, None),
    (-223.9031, 1.223, (1.5186, 69.89)),
    (42.816, 2.098, None),
    (151.8246, 1.2, (1.7495, 35.25)),  # 10
    (30.8506, 3.79, (1.94594, 17.98)),
    (53.8828, 23.577, None),
    (INF, 21.246, None),  # 13: stop
    (108.3408, 3.055, (1.8485, 43.79)),
    (-203.442, 0.2, None),  # 15
    (67.4695, 1.2, (1.85451, 25.15)),
    (31.8859, 6.5, (1.59319, 67.9)),
    (-140.2381, 2.0, None),
    (216.9695, 1.2, (1.8919, 37.13)),
    (33.9171, 3.218, None),  # 20
    (126.0145, 1.2, (1.59349, 67)),
    (27.2774, 3.571, (1.94594, 17.98)),
    (40.9231, 2.0, None),
    (35.5779, 5.995, (1.83481, 42.73)),
    (166.9394, 1.0, None),  # 25
    (117.0398, 2.0, (1.902, 25.26)),
    (22.65, 10.0, (1.762, 40.11)),
    (-2467.5977, 14.472, None),
    (-19.9041, 1.2, (1.5168, 64.13)),
    (-33.779, 16.993141, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    29: (0.0, 1.9594e-05, -1.65107e-08, 2.48794e-10, -8.47293e-13, 1.5741e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12687709B2/example-5")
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

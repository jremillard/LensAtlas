"""US12724252B2/example-4: wide-angle lens, 11 elements, 18.4 mm, f/5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 18.4 / 5.71
HALF_FIELD = 50.285

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.036, 1.2, (1.69343, 53.3)),  # 1
    (7.423, 3.005, None),
    (13.478, 1.0, (1.49782, 82.57)),
    (8.024, 2.676, (1.741855, 43.59)),
    (19.0, 6.923, None),  # 5
    (INF, 0.5, None),  # 6: stop
    (15.28, 1.627, (1.496997, 81.61)),
    (-33.66, 0.2, None),
    (14.812, 0.9, (1.85, 27.03)),
    (8.658, 1.596, (1.90043, 37.37)),  # 10
    (17.168, 1.207, None),
    (41.24, 2.803, (1.496997, 81.61)),
    (-7.645, 0.9, (1.587634, 41.38)),
    (-37.583, 0.5, None),
    (-447.785, 1.941, (1.531131, 55.75)),  # 15
    (-166.952, 3.156, None),
    (-10.496, 1.2, (1.882023, 37.22)),
    (-18.856, 5.855, None),
    (162.352, 3.705, (1.90043, 37.37)),
    (-78.975, 8.610126, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, -5.3759e-06, -3.218e-07, 1.9522e-09, -3.2146e-12),
    2: (-0.308, 2.461e-05, -2.1145e-07, -1.042e-08, -1.1155e-10),
    15: (0.0, 2.4812e-04, -1.1561e-05, 6.9825e-07, -8.7384e-09),
    16: (0.0, 3.225e-04, -1.5148e-05, 3.7657e-07, -3.0591e-10),
    17: (1.0, 2.4715e-04, -1.5123e-05, 1.3715e-07, -3.6625e-09),
    18: (1.0, 2.5191e-04, -8.2472e-06, 1.136e-07, -3.958e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724252B2/example-4")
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

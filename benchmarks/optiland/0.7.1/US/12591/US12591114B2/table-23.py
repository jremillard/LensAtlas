"""US12591114B2/table-23: camera lens, 7 elements, 14.435 mm, f/1.645. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.435 / 1.645
HALF_FIELD = 15.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-21.0378, 2.0356, (1.63, 35.71)),  # 1
    (90.359, 1.3, None),
    (39.6428, 4.0336, (1.68, 31.09)),
    (-81.6552, 0.3124, None),
    (INF, 0.303, None),  # 5: stop
    (13.3886, 5.0337, (1.44, 95.1)),
    (-13.3886, 0.1, None),
    (12.1937, 2.5963, (1.59, 61.25)),
    (72.4279, 0.9, (1.69, 31.16)),
    (9.732, 4.0157, (1.69, 53.35)),  # 10
    (10.9907, 1.7947, None),
    (-96.0347, 2.9347, (1.68, 31.09)),
    (18.6062, 1.0, None),
    (INF, 0.55, (1.52, 64.21)),
    (INF, 1.599, None),  # 15
    (INF, 0.5, (1.52, 64.21)),
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-21.4, -1.433e-04, -6.2796e-06, 9.1669e-08, -2.5156e-11, -6.3307e-11, 6.2426e-13, 3.601e-14),
    4: (90.3151, -4.0975e-05, -3.5927e-06, 1.3933e-07, -2.9167e-09, 4.8797e-11, -8.5504e-13, 2.4389e-14),
    12: (90.6595, -1.927e-03, 2.9788e-05, -6.1005e-06, 3.0942e-07, 9.8562e-09, -1.4336e-09, 2.8091e-11),
    13: (9.4064, -1.1456e-03, -1.7175e-05, 5.2293e-06, -5.1668e-07, 2.5392e-08, -4.9374e-10, -6.3824e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591114B2/table-23")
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
# From surface 13, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[12:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

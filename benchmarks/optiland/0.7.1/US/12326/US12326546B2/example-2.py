"""US12326546B2/example-2: wide-angle lens, 14 elements, 16.783 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 16.783 / 1.88
HALF_FIELD = 52.193

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.843, 5.7211, (1.6, 42.5)),  # 1
    (91.9564, 2.0698, None),
    (44.4694, 1.0, (2.001, 29.1)),
    (13.6355, 5.5303, None),
    (25.2832, 1.0, (1.59282, 68.6)),  # 5
    (15.0521, 4.4138, None),
    (68.243, 1.0, (1.437, 95.1)),
    (27.0668, 3.4423, None),
    (1022.6551, 9.1252, (2.001, 29.1)),
    (-30.429, 2.6271, None),  # 10
    (-11.0311, 2.5587, (1.58699, 59.5)),
    (-16.5763, 3.368, None),
    (INF, 3.5901, None),  # 13: stop
    (38.5424, 5.8745, (1.59282, 68.6)),
    (-38.6003, 1.614, None),  # 15
    (36.0489, 1.0, (1.91082, 35.2)),
    (13.7201, 0.01, (1.56732, 42.8)),
    (13.7201, 7.2573, (1.55032, 75.5)),
    (-186.9828, 2.6754, None),
    (158.4555, 4.5496, (1.55332, 71.7)),  # 20
    (-28.2645, 1.9091, None),
    (-40.8969, 2.8496, (1.80998, 40.9)),
    (312.7381, 6.6243, None),
    (63.045, 8.9169, (1.59282, 68.6)),
    (-26.2804, 0.3668, None),  # 25
    (-53.9077, 3.0232, (2.00069, 25.5)),
    (100.8489, 12.383283, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.581264, 2.78852e-04, -8.15421e-07, 2.8852e-09, 0.0),
    12: (0.0853914, 2.30186e-04, -4.48622e-07, 7.92008e-10, 4.32486e-12),
    20: (0.0, 2.97924e-05, -2.50285e-07, 8.33583e-10, 5.40636e-13),
    21: (0.0, 5.83074e-05, -5.702e-07, 3.1808e-09, -7.9045e-12),
    22: (-0.75483, 1.68171e-04, -8.58948e-07, 3.60406e-09, -9.50933e-12),
    23: (1.0, 1.69256e-04, -3.36321e-07, 6.04185e-10, -4.185e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12326546B2/example-2")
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

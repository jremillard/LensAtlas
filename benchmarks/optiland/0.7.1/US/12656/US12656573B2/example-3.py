"""US12656573B2/example-3: camera lens, 8 elements, 12.2 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6  # not given in the patent
EPD = 12.2 / 1.37
HALF_FIELD = 33.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (-50.102, 1.1, (1.85135, 40.1)),  # 1
    (60.435, 2.82, None),
    (-43.713, 0.44, (1.69895, 30.1)),
    (9.812, 4.2, (1.834, 37.2)),
    (-26.101, 1.24, None),  # 5
    (INF, -0.46, None),  # 6: stop
    (34.752, 3.25, (1.85135, 40.1)),
    (-15.201, 0.1, None),
    (11.387, 2.8, (1.834, 37.2)),
    (69.014, 0.46, (1.95906, 17.5)),  # 10
    (7.552, 3.6, None),
    (-23.007, 2.15, (1.69895, 30.1)),
    (-12.236, 2.19, None),
    (20.283, 1.1, (1.5311, 55.9)),
    (8.129, 1.08, None),  # 15
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 7.6292e-04, -1.51293e-05, 1.1581e-07, -8.03081e-10, 0.0),
    2: (0.0, 1.08116e-03, -9.48912e-06, 6.59401e-08, 0.0, 0.0),
    7: (0.0, -4.96708e-05, -5.81139e-07, 8.30871e-09, -1.26619e-10, 0.0),
    8: (0.0, 5.56396e-06, -2.06162e-08, 4.56601e-10, 0.0, 0.0),
    14: (0.0, -3.77565e-03, 7.45432e-05, -1.07369e-06, 5.61779e-09, 0.0),
    15: (0.0, -3.98006e-03, 9.25568e-05, -2.12771e-06, 2.98794e-08, -2.01103e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12656573B2/example-3")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

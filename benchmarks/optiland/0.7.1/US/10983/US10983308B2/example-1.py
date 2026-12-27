"""US10983308B2/example-1: camera lens, 4 elements, 3.39 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.39 / 2
HALF_FIELD = 36.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.8595, 1.25, (1.6779, 55.5)),  # 1
    (2.9826, 6.05, None),
    (INF, 0.2, None),  # 3: stop
    (3.8074, 2.2, (1.59282, 68.7)),
    (-13.9388, 0.1, None),  # 5
    (4.9105, 2.4, (1.55332, 71.7)),
    (-3.6033, 0.6, (1.82115, 24.1)),
    (14.5391, 3.3558, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.75927, -1.52095e-03, 1.79405e-04, -2.78274e-04, 4.2634e-05, -4.20364e-06),
    7: (-0.384102, 3.30925e-02, -1.52283e-02, 5.35031e-03, -1.10531e-03, 8.11179e-05),
    8: (11.5789, 2.01859e-02, -5.08517e-03, 1.79353e-03, -3.23303e-04, 1.37551e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-1")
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

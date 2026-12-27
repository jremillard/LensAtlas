"""US10983308B2/example-10: camera lens, 5 elements, 5.46 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.46 / 2.06
HALF_FIELD = 39.7951

ROWS = [  # radius, thickness, (index, Abbe number)
    (1000.0, 1.0, (1.587, 59.6)),  # 1
    (5.1317, 6.0139, None),
    (INF, 0.2748, None),  # 3: stop
    (-1000.0, 3.5, (1.55332, 71.7)),
    (-4.3378, 0.9757, None),  # 5
    (-90.7972, 0.7, (1.84666, 23.8)),
    (16.6306, 0.3, None),
    (13.0829, 3.0, (1.61997, 63.8)),
    (-7.6425, 3.7354, None),
    (-5.4473, 0.7, (1.94595, 18)),  # 10
    (-10.047, 2.9001, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.94416e-03, -4.3011e-04, 3.84448e-05, -2.45366e-06, 9.92399e-08, -2.21634e-09, 2.03759e-11),
    2: (-0.250448, 5.81151e-03, -4.46997e-04, 3.07892e-05, 4.87662e-06, -1.30472e-06, 1.16539e-07, -3.69489e-09),
    4: (0.0, -3.77028e-03, 9.786e-05, -1.41468e-04, 3.24402e-05, -3.88823e-06, 1.26596e-07, 3.12906e-09),
    5: (-1.56954, -1.75279e-03, -3.23482e-04, 1.03796e-04, -2.25274e-05, 2.64435e-06, -1.63109e-07, 4.04899e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-10")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

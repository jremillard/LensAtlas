"""US9291800B2/example-3: wide-angle lens, 7 elements, 3 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3 / 1.44
HALF_FIELD = 48.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.748, 0.8, (1.7725, 49.6)),  # 1
    (5.255, 1.19, None),
    (5.981, 0.8, (1.6935, 53.2)),
    (2.585, 5.11, None),
    (28.63, 1.7, (2.001, 29.1)),  # 5
    (-13.722, 2.8, None),
    (INF, 2.47, None),  # 7: stop
    (22.518, 0.8, (1.95906, 17.5)),
    (6.223, 2.66, (1.497, 81.5)),
    (-9.38, 0.1, None),  # 10
    (28.102, 1.53, (1.497, 81.5)),
    (-23.071, 0.05, None),
    (8.429, 2.14, (1.7725, 49.6)),
    (376.608, 3.97, None),
    (INF, 0.5, (1.51633, 64.1)),  # 15
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.32242, 5.20488e-04, -1.48931e-04, 1.11905e-05, -4.18229e-07, 6.39074e-09),
    4: (-0.999466, 3.58264e-03, -4.7468e-04, 4.62609e-05, -2.61091e-06, 5.95543e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291800B2/example-3")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12007538B2/example-6: camera lens, 14 elements, 28 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 28 / 1.42
HALF_FIELD = 37.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.989, 1.8, (1.95906, 17.5)),  # 1
    (30.006, 7.4, None),
    (73.542, 9.0, (1.97859, 20.6)),
    (-290.519, 1.5, (1.47106, 83.9)),
    (24.194, 14.19, None),  # 5
    (-80.0, 1.5, (1.67128, 57.8)),
    (-266.628, 5.0, None),
    (64.626, 5.0, (1.58055, 31.5)),
    (-313.228, 5.0, None),
    (-49.719, 2.0, (1.67038, 26.9)),  # 10
    (44.135, 11.45, (1.56508, 67.1)),
    (-47.302, 5.0, None),
    (INF, 1.5, None),  # 13: stop
    (38.787, 12.51, (1.72714, 54.8)),
    (-74.529, 0.1, None),  # 15
    (52.873, 5.98, (1.95906, 17.5)),
    (-278.535, 1.5, (1.69634, 24.6)),
    (30.0, 11.47, None),
    (-37.873, 1.5, (1.86551, 23.6)),
    (71.699, 0.1, None),  # 20
    (50.125, 6.63, (1.64778, 59.4)),
    (-27.059, 2.0, None),
    (-65.534, 4.9, (1.46434, 85.8)),
    (-26.751, 0.1, None),
    (-42.638, 1.5, (1.98653, 22.1)),  # 25
    (-169.152, 19.93, None),
    (INF, 1.6, (1.51633, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.51782e-06, -2.48754e-09, -2.86357e-12, 2.08832e-15),
    18: (0.0, 6.93613e-06, 1.36289e-08, 3.73232e-11, 0.0),
    21: (0.0, -6.5883e-06, 1.57407e-08, 0.0, 0.0),
    22: (0.0, 8.01595e-06, -8.05336e-09, 5.03912e-11, 0.0),
    25: (0.906819, -4.80133e-06, -6.31428e-09, -2.28939e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12007538B2/example-6")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

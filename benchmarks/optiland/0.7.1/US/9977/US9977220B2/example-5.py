"""US9977220B2/example-5: camera lens, 11 elements, 33.3 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 33.3 / 2.3
HALF_FIELD = 28.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.0, (1.51633, 64.1)),  # 1
    (INF, 2.0, None),
    (-756.254, 2.5, (1.43875, 94.9)),
    (23.669, 5.18, None),
    (241.465, 2.5, (1.497, 81.5)),  # 5
    (30.573, 7.47, None),
    (27.483, 7.8, (1.85478, 24.8)),
    (-257.43, 8.51, None),
    (-37.126, 1.5, (1.85478, 24.8)),
    (18.43, 7.5, (1.59522, 67.7)),  # 10
    (-48.707, 0.1, None),
    (INF, 0.1, None),  # 12: stop
    (25.327, 7.7, (1.59522, 67.7)),
    (-44.495, 7.24, None),
    (-23.719, 2.0, (1.65412, 39.7)),  # 15
    (19.603, 6.9, (1.59522, 67.7)),
    (-119.93, 0.15, None),
    (36.095, 5.7, (1.80809, 22.8)),
    (-117.895, 14.52, None),
    (-20.283, 2.5, (1.83481, 42.7)),  # 20
    (-79.446, 0.3, None),
    (39.556, 5.35, (1.883, 40.8)),
    (87.585, 7.98, None),
    (INF, 1.0, (1.51, 63)),
    (INF, 1.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 2.1357e-05, -2.67694e-08, 2.07658e-10, -1.60296e-12, 3.19219e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9977220B2/example-5")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

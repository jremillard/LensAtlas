"""US9291800B2/example-1: wide-angle lens, 7 elements, 2.9 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.9 / 1.85
HALF_FIELD = 48.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.506, 0.8, (1.804, 46.6)),  # 1
    (4.605, 1.06, None),
    (5.351, 0.8, (1.58313, 59.4)),
    (2.411, 5.32, None),
    (44.521, 1.72, (2.00069, 25.5)),  # 5
    (-11.719, 2.47, None),
    (INF, 1.87, None),  # 7: stop
    (23.066, 0.8, (1.95906, 17.5)),
    (5.578, 3.43, (1.55332, 71.7)),
    (-8.933, 0.15, None),  # 10
    (20.695, 1.63, (1.497, 81.5)),
    (-30.189, 0.09, None),
    (9.814, 1.89, (1.7725, 49.6)),
    (184.683, 3.99, None),
    (INF, 0.5, (1.51633, 64.1)),  # 15
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.04978, 1.81276e-03, -2.22766e-04, 1.40361e-05, -5.52816e-07, 1.00402e-08),
    4: (-0.951025, 5.11349e-03, -4.40018e-04, 3.54637e-05, -3.15904e-06, 1.08491e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291800B2/example-1")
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

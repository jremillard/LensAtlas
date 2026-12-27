"""US12455431B2/example-6: camera lens, 9 elements, 8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 8 / 2.88
HALF_FIELD = 44.623

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.24, 0.4, (1.51742, 52.4)),  # 1
    (3.506, 3.66, None),
    (-7.157, 0.35, (1.51742, 52.4)),
    (8.131, 1.37, (1.90043, 37.4)),
    (-10.178, 0.8, None),  # 5
    (INF, 0.8, None),  # 6: stop
    (12.736, 2.8, (1.59201, 67)),
    (-7.907, 0.14, None),
    (-11.376, 0.35, (1.80809, 22.8)),
    (11.376, 0.57, None),  # 10
    (14.397, 1.37, (1.85135, 40.1)),
    (-9.529, 1.7, None),
    (-34.193, 0.4, (1.963, 24.1)),
    (23.172, 2.4, None),
    (45.086, 2.29, (1.6707, 19.3)),  # 15
    (-40.653, 0.5, None),
    (11.289, 0.8, (1.5316, 55.8)),
    (7.387, 0.6, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 1.2, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -1.75746e-03, -4.64106e-06, -2.08667e-05, 0.0, 0.0, 0.0),
    8: (0.0, -5.39088e-03, 3.4682e-04, -2.18984e-05, 0.0, 0.0, 0.0),
    11: (0.0, -3.25242e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 7.18016e-05, -1.64095e-04, 7.39502e-06, -2.03249e-07, 0.0, 0.0),
    15: (0.0, 1.64948e-03, -1.11437e-04, 4.29921e-06, -9.3644e-08, 1.10782e-09, -5.68321e-12),
    16: (0.0, 1.79573e-03, -1.15037e-04, 2.82313e-06, -2.42846e-08, 8.10346e-12, 0.0),
    17: (0.0, -4.54637e-03, 1.22575e-04, -1.07025e-06, 0.0, 0.0, 0.0),
    18: (0.0, -5.80361e-03, 1.52777e-04, -1.63066e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455431B2/example-6")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

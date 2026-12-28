"""US12007538B2/example-4: camera lens, 15 elements, 34.99 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 34.99 / 1.42
HALF_FIELD = 31.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.481, 1.8, (1.56104, 67.5)),  # 1
    (27.165, 7.96, None),
    (85.118, 6.37, (1.98382, 23.2)),
    (-79.575, 1.5, (1.70805, 23.1)),
    (200.0, 5.0, None),  # 5
    (-53.905, 1.5, (1.75783, 21.3)),
    (4005.431, 5.0, None),
    (-346.838, 5.0, (1.8135, 41)),
    (-55.152, 7.79, None),
    (-35.679, 2.0, (1.60804, 34.7)),  # 10
    (57.096, 8.94, (1.72164, 55)),
    (-48.302, 5.0, None),
    (INF, 1.5, None),  # 13: stop
    (38.259, 7.9, (1.72916, 54.7)),
    (-297.694, 0.1, None),  # 15
    (41.058, 2.51, (1.95906, 17.5)),
    (46.349, 1.5, (1.95097, 23.6)),
    (36.525, 13.68, None),
    (-24.299, 1.92, (1.79648, 23.4)),
    (-334.89, 0.1, None),  # 20
    (96.418, 7.0, (1.89042, 34.5)),
    (-25.452, 2.0, None),
    (-46.469, 6.0, (1.48874, 79.6)),
    (-27.438, 0.1, None),
    (-62.014, 1.5, (2.0009, 28.6)),  # 25
    (168.826, 4.41, None),
    (-69.131, 2.0, (1.99637, 28.1)),
    (-99.997, 9.0, None),
    (INF, 1.6, (1.51633, 64.1)),
    (INF, 1.0, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0697036, 2.89112e-06, 1.10152e-09, 4.71797e-12, -8.51459e-15),
    18: (-0.219174, 4.88411e-06, 8.32575e-09, 3.36589e-11, 6.01223e-14),
    21: (0.0, -4.89034e-06, 2.32513e-08, -3.72112e-11, 3.61493e-14),
    22: (0.0, 1.13629e-05, 2.14897e-09, 2.60152e-11, 0.0),
    25: (0.906819, -1.12883e-05, -1.68567e-08, -5.89874e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12007538B2/example-4")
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

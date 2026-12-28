"""US12360339B2/embodiment-5: camera lens, 8 elements, 20.1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 20.1 / 2.9
HALF_FIELD = 42.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (370.091, 1.2, (1.6516, 58.5)),  # 1
    (10.962, 11.82, None),
    (23.532, 2.35, (1.816, 46.6)),
    (-261.263, 1.97, None),
    (INF, 1.8, None),  # 5: stop
    (55.0, 6.46, (1.816, 46.6)),
    (-9.617, 0.91, (1.90366, 31.3)),
    (-22.024, 4.64, None),
    (-15.178, 0.92, (1.69895, 30.1)),
    (37.405, 3.54, (1.59282, 68.6)),  # 10
    (-45.47, 2.59, None),
    (-18.407, 2.1, (1.5311, 55.9)),
    (-15.903, 6.8, None),
    (111.462, 5.73, (1.51633, 64.1)),
    (-53.364, 11.16, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (0.0, -4.23116e-05, -3.29069e-07, 3.49757e-08, -2.97301e-10, 7.14062e-13, -9.3972e-16),
    13: (0.0, 5.00081e-05, -5.09273e-07, 3.35843e-08, -2.22271e-10, 2.0327e-13, 1.10164e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12360339B2/embodiment-5")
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

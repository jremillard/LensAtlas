"""US10802246B2/data-4: camera lens, 11 elements, 28.8 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 28.8 / 1.85
HALF_FIELD = 36.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (-900.11, 1.0, (1.7552, 27.5)),  # 1
    (27.237, 9.93, None),
    (56.836, 4.31, (1.8515, 40.8)),
    (-67.479, 1.08, None),
    (-63.569, 1.3, (1.48749, 70.2)),  # 5
    (16.463, 5.5, (1.804, 46.6)),
    (245.867, 6.37, None),
    (INF, 2.32, None),  # 8: stop
    (63.799, 1.9, (1.6968, 55.5)),
    (-272.023, 2.75, None),  # 10
    (-41.949, 1.3, (1.58313, 59.4)),
    (-63.818, 0.51, None),
    (-106.259, 5.02, (1.883, 40.8)),
    (-11.579, 1.0, (1.85478, 24.8)),
    (55.726, 6.59, None),  # 15
    (143.732, 7.32, (1.91082, 35.3)),
    (-33.749, 0.95, None),
    (-556.059, 3.57, (1.72916, 54.7)),
    (-59.257, 8.89, None),
    (-29.069, 1.7, (1.85478, 24.8)),  # 20
    (-132.084, 7.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.74741e-05, -1.39075e-07, 2.72538e-10, -2.76189e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10802246B2/data-4")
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

"""US10866390B2/embodiment-1: camera lens, 13 elements, 85 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 85 / 1.24
HALF_FIELD = 14.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.53, 6.03, (1.6968, 55.5)),  # 1
    (99.208, 0.3, None),
    (46.657, 12.2, (1.497, 81.5)),
    (140.163, 0.3, None),
    (39.897, 12.87, (1.497, 81.5)),  # 5
    (141.407, 0.5, None),
    (75.227, 2.5, (1.72047, 34.7)),
    (26.935, 12.63, None),
    (INF, 9.33, None),  # 9: stop
    (-49.201, 1.6, (1.66565, 35.6)),  # 10
    (43.01, 1.0, (1.60401, 24.2)),
    (56.494, 8.29, (1.83481, 42.7)),
    (-49.013, 2.53, None),
    (-35.535, 1.6, (1.5927, 35.3)),
    (100.447, 5.64, (1.90043, 37.4)),  # 15
    (-69.073, 1.5, None),
    (165.335, 12.17, (1.804, 46.5)),
    (-33.48, 2.5, (1.6727, 32.1)),
    (254.467, 5.57, None),
    (-46.175, 2.0, (1.48749, 70.2)),  # 20
    (110.287, 4.95, (1.90043, 37.4)),
    (-167.036, 13.31, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.58048e-06, 6.11191e-11, 2.02073e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10866390B2/embodiment-1")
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

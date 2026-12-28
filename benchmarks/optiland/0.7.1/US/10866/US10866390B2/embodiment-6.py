"""US10866390B2/embodiment-6: camera lens, 12 elements, 75 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 75 / 1.24
HALF_FIELD = 16.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.579, 5.34, (1.6968, 55.5)),  # 1
    (150.0, 0.3, None),
    (48.429, 7.61, (1.497, 81.5)),
    (89.659, 0.3, None),
    (44.116, 13.84, (1.497, 81.5)),  # 5
    (228.633, 2.69, None),
    (76.551, 2.5, (1.72047, 34.7)),
    (27.773, 11.17, None),
    (INF, 9.33, None),  # 9: stop
    (-71.359, 1.6, (1.66565, 35.6)),  # 10
    (73.422, 7.7, (1.83481, 42.7)),
    (-57.245, 1.84, None),
    (-36.432, 1.6, (1.5927, 35.3)),
    (88.515, 6.9, (1.90043, 37.4)),
    (-52.307, 1.5, None),  # 15
    (138.539, 13.58, (1.804, 46.5)),
    (-31.345, 2.5, (1.6727, 32.1)),
    (200.147, 7.46, None),
    (-37.384, 2.0, (1.48749, 70.2)),
    (-264.397, 3.0, (1.90043, 37.4)),  # 20
    (-120.389, 13.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -2.224e-06, -1.46774e-10, 5.18253e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10866390B2/embodiment-6")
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

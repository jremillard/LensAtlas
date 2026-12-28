"""US10866390B2/embodiment-4: camera lens, 12 elements, 85 mm, f/1.24. Optiland 0.7.1.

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
    (88.805, 6.04, (1.6968, 55.5)),  # 1
    (150.0, 0.3, None),
    (48.997, 10.59, (1.497, 81.5)),
    (112.314, 0.3, None),
    (44.793, 14.92, (1.497, 81.5)),  # 5
    (178.34, 0.5, None),
    (78.439, 4.67, (1.72047, 34.7)),
    (27.087, 12.25, None),
    (INF, 9.33, None),  # 9: stop
    (-64.767, 1.6, (1.66565, 35.6)),  # 10
    (90.627, 8.98, (1.83481, 42.7)),
    (-61.973, 2.16, None),
    (-34.695, 1.6, (1.5927, 35.3)),
    (103.606, 6.42, (1.90043, 37.4)),
    (-52.401, 1.93, None),  # 15
    (143.075, 13.75, (1.804, 46.5)),
    (-36.574, 2.5, (1.6727, 32.1)),
    (213.011, 7.26, None),
    (-46.532, 2.0, (1.48749, 70.2)),
    (934.103, 3.7, (1.90043, 37.4)),  # 20
    (-129.514, 13.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.32313e-06, -3.85588e-11, 1.21051e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10866390B2/embodiment-4")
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

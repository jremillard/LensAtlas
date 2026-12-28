"""US10866390B2/embodiment-5: camera lens, 12 elements, 95 mm, f/1.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 95 / 1.26
HALF_FIELD = 12.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (89.548, 8.89, (1.6968, 55.5)),  # 1
    (150.0, 0.3, None),
    (56.578, 14.91, (1.497, 81.5)),
    (243.034, 0.3, None),
    (49.543, 13.26, (1.497, 81.5)),  # 5
    (153.368, 0.5, None),
    (113.69, 10.0, (1.72047, 34.7)),
    (28.623, 11.65, None),
    (INF, 9.33, None),  # 9: stop
    (-66.946, 3.0, (1.66565, 35.6)),  # 10
    (82.011, 10.14, (1.83481, 42.7)),
    (-67.09, 1.88, None),
    (-36.739, 2.0, (1.5927, 35.3)),
    (91.601, 7.47, (1.90043, 37.4)),
    (-60.606, 1.5, None),  # 15
    (129.962, 10.12, (1.804, 46.5)),
    (-34.529, 2.5, (1.6727, 32.1)),
    (249.829, 5.85, None),
    (-40.287, 4.0, (1.48749, 70.2)),
    (591.791, 7.21, (1.90043, 37.4)),  # 20
    (-78.638, 13.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -6.69904e-07, 1.0385e-10, 1.67742e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10866390B2/embodiment-5")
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

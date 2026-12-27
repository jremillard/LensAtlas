"""US8400719B2/example-9: camera lens, 9 elements, 14.42 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.42 / 1.76
HALF_FIELD = 37.6445

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.7431, 1.8671, (1.84666, 23.8)),  # 1
    (38.0901, 0.2, None),
    (21.2265, 1.0, (1.51788, 70.1)),
    (9.1833, 7.6285, None),
    (INF, 4.07, None),  # 5: stop
    (-7.7957, 0.7, (1.72969, 27.8)),
    (194.3738, 0.01, (1.56732, 42.8)),
    (194.3738, 2.7418, (1.883, 40.8)),
    (-11.5752, 0.2, None),
    (20.3886, 4.5501, (1.883, 40.8)),  # 10
    (-14.8361, 0.01, (1.56732, 42.8)),
    (-14.8361, 0.7, (1.68612, 30.1)),
    (18.7385, 1.2426, None),
    (28.1224, 2.8551, (1.68863, 52.9)),
    (-29.0261, 16.219651, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.32817e-05, 1.06455e-07, 2.5189e-09),
    15: (-1.0, 9.17495e-05, 3.98302e-09, 4.41564e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-9")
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

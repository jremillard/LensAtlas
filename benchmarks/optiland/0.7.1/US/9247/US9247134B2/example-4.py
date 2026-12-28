"""US9247134B2/example-4: camera lens, 8 elements, 23 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 23 / 2.03
HALF_FIELD = 31.691

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.647, 1.5, (1.48749, 70.45)),  # 1
    (10.469, 11.337, None),
    (-12.55, 6.387, (1.91082, 35.25)),
    (-16.225, 0.2, None),
    (35.186, 4.759, (1.8042, 46.49)),  # 5
    (-19.83, 0.8, (1.84666, 23.78)),
    (-61.072, 0.8, None),
    (INF, 2.5, None),  # 8: stop
    (203.712, 0.8, (1.497, 81.61)),
    (19.626, 5.908, None),  # 10
    (15.946, 6.031, (1.58313, 59.38)),
    (-22.815, 0.2, None),
    (-643.993, 0.8, (1.70154, 41.15)),
    (10.616, 4.146, (1.497, 81.61)),
    (29.573, 15.833, None),  # 15
    (INF, 3.0, (1.5168, 64.2)),
    (INF, 1.003251, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.4034e-05, 3.30155e-08, 0.0),
    12: (0.0, 5.59929e-05, -3.22955e-08, 4.40878e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9247134B2/example-4")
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

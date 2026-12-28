"""US8861085B2/example-4: camera lens, 9 elements, 28.59 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 28.59 / 2.86
HALF_FIELD = 37.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.759, 3.38, (1.51633, 64.1)),  # 1
    (114.479, 0.2, None),
    (43.822, 1.5, (1.62041, 60.3)),
    (21.579, 4.5, None),
    (63.834, 1.5, (1.48749, 70.2)),  # 5
    (17.764, 14.96, None),
    (26.654, 4.18, (1.834, 37.2)),
    (-36.597, 2.04, (1.6727, 32.1)),
    (46.052, 2.43, None),
    (196.376, 2.15, (1.72916, 54.7)),  # 10
    (-106.712, 1.8, None),
    (INF, 6.66, None),  # 12: stop
    (-13.039, 1.0, (1.7552, 27.5)),
    (-50.924, 3.24, (1.6516, 58.5)),
    (-15.351, 0.2, None),  # 15
    (-102.727, 3.31, (1.58313, 59.4)),
    (-21.387, 38.58, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -2.36497e-05, -9.4995e-09, -9.09637e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861085B2/example-4")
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

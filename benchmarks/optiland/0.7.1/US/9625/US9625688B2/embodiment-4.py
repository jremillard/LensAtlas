"""US9625688B2/embodiment-4: camera lens, 10 elements, 34.47 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 34.47 / 2.05
HALF_FIELD = 32.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (156.683, 2.0, (1.48749, 70.2)),  # 1
    (39.154, 3.56, None),
    (75.419, 4.65, (1.7725, 49.6)),
    (-24596.307, 10.41, None),
    (-220.72, 1.5, (1.58144, 40.8)),  # 5
    (19.974, 7.76, None),
    (32.644, 4.39, (1.883, 40.8)),
    (-112.408, 4.77, None),
    (-61.668, 3.78, (1.883, 40.8)),
    (-20.465, 1.0, (1.62004, 36.3)),  # 10
    (114.664, 2.62, None),
    (INF, 2.52, None),  # 12: stop
    (74.645, 2.15, (1.72916, 54.7)),
    (-129.232, 5.32, None),
    (-16.296, 0.95, (1.738, 32.3)),  # 15
    (-293.682, 5.27, (1.59522, 67.7)),
    (-20.362, 0.2, None),
    (-67.364, 3.35, (1.58313, 59.4)),
    (-22.066, 38.292492, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -1.61559e-05, 3.7481e-09, -5.07547e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625688B2/embodiment-4")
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

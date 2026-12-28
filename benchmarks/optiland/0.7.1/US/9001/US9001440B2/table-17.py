"""US9001440B2/table-17: camera lens, 10 elements, 36.12 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 36.12 / 2.9
HALF_FIELD = 22.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (258.572, 1.5, (1.76932, 48.7)),  # 1
    (20.334, 16.806, None),
    (32.19, 5.67, (1.835, 37.3)),
    (-72.697, 1.162, None),
    (267.166, 6.741, (1.58031, 54.8)),  # 5
    (-16.057, 1.2, (1.58144, 40.9)),
    (126.981, 7.0, None),
    (INF, 2.636, None),  # 8: stop
    (-18.604, 1.2, (1.68893, 31.2)),
    (33.506, 4.471, (1.497, 81.6)),  # 10
    (-27.091, 0.2, None),
    (100.342, 3.329, (1.7, 56.5)),
    (-34.961, 3.0, None),
    (119.502, 1.2, (1.49745, 69.1)),
    (42.359, 6.393, None),  # 15
    (-224.093, 2.787, (1.834, 37.3)),
    (-47.744, 0.759, None),
    (-33.324, 1.2, (1.7725, 49.6)),
    (-45.404, 36.000879, None),
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, 6.927e-06, 5.551e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001440B2/table-17")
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

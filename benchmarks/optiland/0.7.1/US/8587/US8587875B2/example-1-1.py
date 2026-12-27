"""US8587875B2/example-1-1: camera lens, 7 elements, 5.15 mm, f/2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 5.15 / 2.74
HALF_FIELD = 38.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.1579, 0.95, (1.84973, 40.3)),  # 1
    (4.8867, 2.3, None),
    (8.9145, 1.55, (1.92286, 20.88)),
    (16.5874, 15.3894, None),
    (INF, -0.5, None),  # 5: stop
    (5.85, 1.4, (1.77377, 47.18)),
    (45.3904, 0.1, None),
    (5.2405, 1.6, (1.71999, 50.24)),
    (-113.6153, 0.4, (2.0033, 28.27)),
    (3.5525, 0.57, None),  # 10
    (19.2838, 1.15, (1.65844, 50.88)),
    (-20.0191, 5.0523, None),
    (19.0671, 1.5, (1.603, 65.47)),
    (-41.0965, 2.2303, None),
    (INF, 0.21, (1.5168, 64.12)),  # 15
    (INF, 0.29, None),
    (INF, 0.5, (1.5168, 64.12)),
    (INF, 0.599616, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8129, 2.5493e-04, 3.9905e-06, -5.5879e-08, 7.8731e-10),
    6: (-0.9266, 3.5438e-04, 3.0451e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587875B2/example-1-1")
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

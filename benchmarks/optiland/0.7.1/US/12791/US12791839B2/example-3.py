"""US12791839B2/example-3: camera lens, 6 elements, 26.3 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 26.3 / 3.2
HALF_FIELD = 39.392

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.659, 1.08, (1.95375, 32.3)),  # 1
    (30.241, 0.45, (1.84666, 23.8)),
    (18.784, 2.18, None),
    (INF, 1.73, None),  # 4: stop
    (-11.073, 0.5, (1.75211, 25)),  # 5
    (40.242, 2.81, (1.883, 40.8)),
    (-20.286, 0.2, None),
    (71.833, 3.32, (1.883, 40.8)),
    (-21.327, 6.04, None),
    (-10.968, 1.7, (1.535, 55.7)),  # 10
    (-21.394, 14.99, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 1.10643e-04, -2.30262e-08, -2.9055e-09),
    11: (0.0, 1.79791e-04, -5.25593e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791839B2/example-3")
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

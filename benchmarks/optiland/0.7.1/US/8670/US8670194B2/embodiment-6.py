"""US8670194B2/embodiment-6: camera lens, 8 elements, 13.669 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 13.669 / 2.58
HALF_FIELD = 38.8794

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.823, 0.7, (1.523, 70.1)),  # 1
    (7.9911, 4.8229, None),
    (-8.9782, 0.45, (1.8061, 33.3)),
    (-24.0973, 0.2, None),
    (19.0965, 2.3401, (1.8047, 41)),  # 5
    (-11.7632, -0.2, None),
    (INF, 5.1963, None),  # 7: stop
    (INF, 1.8598, None),
    (-5.9431, 0.45, (1.84666, 23.8)),
    (-24.3314, 0.01, (1.56732, 42.8)),  # 10
    (-24.3314, 2.7698, (1.7725, 49.6)),
    (-7.431, 0.2, None),
    (119.2595, 2.761, (1.80359, 40.8)),
    (-15.0188, 1.6702, None),
    (-16.5468, 0.5, (1.84666, 23.8)),  # 15
    (-26.1694, 14.468855, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.7e-06, -3.23e-06, 1.68e-07, -2.82e-09),
    6: (0.0, 1.44e-04, 4.69e-06, -3.93e-07, 1.19e-08),
    14: (0.0, 7.94e-05, 2.04e-07, -2.42e-09, 3.89e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-6")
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

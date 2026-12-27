"""US8717682B2/embodiment-8: camera lens, 8 elements, 14.45 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 14.45 / 2.58
HALF_FIELD = 37.3842

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.6723, 0.5, (1.6968, 55.5)),  # 1
    (7.38, 3.8497, None),
    (-60.5713, 0.5, (1.48749, 70.4)),
    (12.1857, 2.1853, (1.83481, 42.7)),
    (-40.766, 1.225, None),  # 5
    (INF, 2.5, None),  # 6: stop
    (INF, 0.7816, None),
    (-22.4209, 1.4083, (1.48749, 70.4)),
    (-11.9289, 1.3854, None),
    (-6.915, 0.5, (1.78472, 25.7)),  # 10
    (33.4568, 3.4451, (1.80359, 40.8)),
    (-7.5805, 2.6772, None),
    (32.943, 2.1261, (1.67791, 55.5)),
    (-55.6557, 1.4, None),
    (-52.3953, 0.7, (1.684, 31.3)),  # 15
    (572.1971, 15.215001, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 1.24e-04, 1.37e-06, -4.5e-09, 7.24e-10),
    15: (0.0, 5.03e-05, -9.57e-07, 7.44e-09, -4.21e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8717682B2/embodiment-8")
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

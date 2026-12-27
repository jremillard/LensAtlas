"""US8964096B2/embodiment-4: camera lens, 8 elements, 51.5 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 51.5 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.765, 5.861, (1.834807, 42.7)),  # 1
    (260.12, 0.1, None),
    (25.471, 4.5, (1.90366, 35.5)),
    (39.023, 1.8, None),
    (57.837, 1.6, (1.761818, 40.1)),  # 5
    (17.263, 9.774, None),
    (INF, 7.652, None),  # 7: stop
    (-21.469, 1.8, (1.84666, 23.7)),
    (127.101, 6.0, (1.83481, 42.7)),
    (-33.598, 0.2, None),  # 10
    (891.958, 4.5, (1.910822, 35.2)),
    (-76.92, 0.5, None),
    (-131.2, 5.0, (1.910822, 35.2)),
    (-31.165, 1.5, (1.786651, 25.6)),
    (-40.607, 37.805482, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.25e-07, 0.0, 0.0, 0.0),
    12: (0.0, 2.47e-06, -2.4e-09, 1.92e-11, -4.33e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964096B2/embodiment-4")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

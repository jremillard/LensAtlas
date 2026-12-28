"""US8587880B2/example-2: camera lens, 8 elements, 23.7 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 23.7 / 2.06
HALF_FIELD = 30.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.343, 0.91, (1.72825, 28.5)),  # 1
    (9.197, 3.26, (1.883, 40.8)),
    (69.15, 0.9, None),
    (INF, 4.53, None),  # 4: stop
    (-17.718, 2.17, (1.883, 40.8)),  # 5
    (-13.534, 0.53, None),
    (-10.422, 0.91, (1.5927, 35.3)),
    (12.968, 7.26, (1.883, 40.8)),
    (-17.423, 0.2, None),
    (209.56, 2.5, (1.69098, 52.9)),  # 10
    (222.28, 4.6, None),
    (-12.378, 1.1, (1.80809, 22.8)),
    (-41.486, 0.2, None),
    (46.912, 3.06, (1.883, 40.8)),
    (INF, 2.8, None),  # 15
    (INF, 2.33, (1.5168, 64.2)),
    (INF, 1.075992, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, 1.5387555e-03, -1.0083693e-03, 2.5302484e-04, -3.7318858e-05, 1.2445779e-06, 1.7628586e-07, -2.256765e-09, -1.3165662e-09, -7.4020544e-11, 2.2800065e-12, 6.8038651e-13, 5.4081154e-14, -2.6496639e-16, -3.0600663e-16, 3.3201824e-17, 5.6387536e-18, -1.7292708e-19, -1.0548607e-19),
    11: (-1.0, 2.0469475e-03, -1.1954551e-03, 2.8785088e-04, -3.6269736e-05, 1.0269057e-06, 7.6926863e-08, 4.4207274e-09, 2.5592898e-11, -4.7317498e-11, -6.663465e-12, -3.9103897e-13, 1.0351808e-14, 5.0304164e-15, 3.282499e-16, 6.0133134e-17, 2.1900407e-18, -2.6472656e-19, -6.9192484e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587880B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 15, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

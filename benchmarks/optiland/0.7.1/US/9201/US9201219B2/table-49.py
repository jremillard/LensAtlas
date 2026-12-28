"""US9201219B2/table-49: camera lens, 10 elements, 90.04 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 90.04 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1977.748, 2.5, (1.8061, 40.7)),  # 1
    (47.374, 11.87, None),
    (64.269, 7.09, (1.8061, 33.3)),
    (-893.056, 3.58, None),
    (66.415, 10.0, (1.497, 81.6)),  # 5
    (-121.009, 10.33, None),
    (-101.977, 1.8, (1.62004, 36.3)),
    (206.839, 3.67, None),
    (INF, 6.87, None),  # 9: stop
    (-32.907, 2.0, (1.6727, 32.2)),  # 10
    (716.307, 7.88, (1.497, 81.6)),
    (-33.126, 1.84, None),
    (176.357, 5.65, (1.80139, 45.5)),
    (-98.056, 5.5, None),
    (-602.49, 1.65, (1.51742, 52.2)),  # 15
    (78.473, 3.12, None),
    (119.015, 5.32, (1.8045, 39.6)),
    (-78.728, 5.05, None),
    (-61.01, 1.65, (1.59551, 39.2)),
    (149.789, 69.852993, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 9.099e-07, 2.694e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-49")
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

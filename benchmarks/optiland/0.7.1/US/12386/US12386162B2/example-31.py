"""US12386162B2/example-31: camera lens, 12 elements, 85 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 85 / 1.42
HALF_FIELD = 14.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-79.06766, 3.0, (1.6727, 32.2)),  # 1
    (104.61579, 5.11, None),
    (243.58488, 6.5, (1.94595, 18)),
    (-628.66078, 0.3, None),
    (109.12437, 16.5, (1.59282, 68.6)),  # 5
    (-110.85187, 0.1, None),
    (63.25612, 11.5, (1.7725, 49.6)),
    (360.60495, 0.2, None),
    (52.11101, 8.5, (1.59282, 68.7)),
    (88.79834, 0.2, None),  # 10
    (71.03249, 8.5, (1.59282, 68.6)),
    (-790.772, 2.5, (1.85025, 30)),
    (30.29304, 9.299, None),
    (INF, 23.433, None),  # 14: stop
    (-35.50553, 1.5, (1.6727, 32.2)),  # 15
    (-19114.075, 1.5, None),
    (96.59624, 6.0, (1.77377, 47.2)),
    (-65.15132, 1.5, None),
    (-154.43166, 6.0, (1.497, 81.6)),
    (-40.92465, 3.5, None),  # 20
    (-793.0936, 4.0, (1.94595, 18)),
    (-123.62638, 9.551, None),
    (-59.68219, 2.0, (1.64769, 33.7)),
    (388.46258, 11.071, None),
    (INF, 2.0, (1.5168, 63.9)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.31502e-07, -4.6901e-11, 1.13722e-14, -8.3454e-18),
    18: (0.0, 2.9656e-06, 2.23513e-09, -5.41262e-12, 7.26232e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-31")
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
# From surface 24, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[23:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

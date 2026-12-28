"""US11536934B2/example-8: camera lens, 15 elements, 22 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 22 / 1.42
HALF_FIELD = 44.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.579, 1.5, (1.497, 81.6)),  # 1
    (23.0, 12.46, None),
    (-662.124, 1.8, (1.437, 95.1)),
    (28.061, 9.97, None),
    (-50.605, 2.0, (1.80809, 22.8)),  # 5
    (381.347, 7.33, (1.88202, 37.2)),
    (-40.191, 5.0, None),
    (62.149, 3.88, (2.00069, 25.5)),
    (3570.991, 2.0, None),
    (100.0, 10.0, (1.437, 95.1)),  # 10
    (-40.0, 2.0, (1.64769, 33.8)),
    (26.371, 4.0, None),
    (34.786, 10.0, (1.55032, 75.5)),
    (-36.672, 0.0, None),
    (INF, 2.0, None),  # 15: stop
    (41.2, 3.0, (1.95906, 17.5)),
    (100.0, 1.5, (1.69369, 23.7)),
    (26.956, 10.4, None),
    (65.399, 1.5, (1.81328, 19.9)),
    (34.046, 4.7, (1.72916, 54.7)),  # 20
    (-123.693, 4.4, None),
    (111.407, 1.5, (1.90366, 31.3)),
    (51.623, 5.9, (1.497, 81.6)),
    (-61.553, 6.18, None),
    (-60.532, 1.5, (1.497, 81.6)),  # 25
    (-2000.0, 9.0, None),
    (INF, 1.6, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 6.43021e-07, 7.39214e-11, -5.57224e-12, 0.0),
    25: (0.0, -6.56028e-05, 1.75805e-07, 1.95029e-10, -7.55772e-13),
    26: (0.0, -4.27544e-05, 1.79627e-07, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11536934B2/example-8")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

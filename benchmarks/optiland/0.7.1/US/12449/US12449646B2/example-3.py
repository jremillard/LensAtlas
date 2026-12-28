"""US12449646B2/example-3: telephoto lens, 17 elements, 131 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 131 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (86.498, 6.69, (1.92286, 20.9)),  # 1
    (235.625, 0.2, None),
    (60.577, 8.82, (1.497, 81.5)),
    (168.618, 0.55, None),
    (52.534, 9.97, (1.497, 81.5)),  # 5
    (275.648, 3.08, (1.78472, 25.7)),
    (34.757, 2.85, None),
    (46.066, 10.13, (1.497, 81.5)),
    (-139.533, 2.2, (1.8061, 33.3)),
    (-826.909, 3.3, None),  # 10
    (INF, 3.05, None),  # 11: stop
    (-5044.109, 1.28, (1.59349, 67)),
    (36.577, 22.6, None),
    (99.29, 1.28, (1.94594, 18)),
    (40.678, 4.71, (1.6516, 58.5)),  # 15
    (-208.565, 1.8, None),
    (-235.148, 2.58, (1.94594, 18)),
    (-56.256, 0.95, None),
    (-61.19, 1.16, (2.001, 29.1)),
    (73.431, 2.0, None),  # 20
    (44.132, 8.83, (1.804, 46.5)),
    (-36.777, 1.4, (1.8, 29.8)),
    (62.842, 4.54, None),
    (51.842, 7.88, (1.80518, 25.5)),
    (-72.292, 0.2, None),  # 25
    (-157.559, 1.72, (1.497, 81.5)),
    (38.035, 3.34, None),
    (48.774, 3.41, (1.92286, 20.9)),
    (115.741, 11.05, None),
    (-26.93, 1.64, (1.62299, 58.2)),  # 30
    (-46.796, 13.0, None),
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12449646B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[30:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12386162B2/example-29: camera lens, 11 elements, 85 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 85 / 1.85
HALF_FIELD = 14.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-75.54007, 2.5, (1.6727, 32.2)),  # 1
    (-147.5455, 0.3, None),
    (88.89576, 4.5, (1.94595, 18)),
    (118.01688, 0.648, None),
    (127.59306, 6.0, (1.804, 46.6)),  # 5
    (-246.54425, 0.1, None),
    (47.61283, 6.0, (1.59282, 68.6)),
    (67.76235, 0.2, None),
    (40.0, 10.476, (1.59282, 68.7)),
    (-185.31557, 2.5, (1.6727, 32.2)),  # 10
    (26.38137, 6.867, None),
    (INF, 21.713, None),  # 12: stop
    (-28.70718, 1.5, (1.64769, 33.7)),
    (-336.87946, 1.5, None),
    (97.83173, 5.0, (1.77377, 47.2)),  # 15
    (-54.59764, 1.5, None),
    (-87.32308, 4.5, (1.497, 81.6)),
    (-32.94421, 13.783, None),
    (3326.0574, 4.0, (1.94595, 18)),
    (-105.25167, 4.274, None),  # 20
    (-57.51449, 2.0, (1.64769, 33.7)),
    (111.93382, 12.435, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 4.61985e-06, 4.41333e-09, -1.50995e-11, 2.98769e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-29")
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
# From surface 22, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[21:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

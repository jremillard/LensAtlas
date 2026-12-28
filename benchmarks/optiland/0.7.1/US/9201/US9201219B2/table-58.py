"""US9201219B2/table-58: camera lens, 10 elements, 89.37 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.37 / 2.88
HALF_FIELD = 21.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (155.398, 2.5, (1.70154, 41.2)),  # 1
    (37.772, 16.03, None),
    (57.814, 6.31, (1.80518, 25.5)),
    (282.286, 3.27, None),
    (60.821, 7.41, (1.497, 81.6)),  # 5
    (-115.678, 8.87, None),
    (-169.067, 1.8, (1.80518, 25.5)),
    (106.362, 4.37, None),
    (INF, 6.96, None),  # 9: stop
    (-34.513, 2.0, (1.7495, 35)),  # 10
    (274.491, 8.64, (1.497, 81.6)),
    (-31.492, 0.63, None),
    (97.553, 4.96, (1.80139, 45.5)),
    (-115.663, 9.89, None),
    (-615.431, 1.65, (1.51742, 52.2)),  # 15
    (66.861, 3.56, None),
    (126.336, 5.3, (1.8061, 33.3)),
    (-87.112, 7.24, None),
    (-70.372, 1.65, (1.6727, 32.2)),
    (244.535, 67.44279, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 9.759e-07, 2.538e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-58")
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

"""US9256059B2/example-6: camera lens, 18 elements, 18.5 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 18.5 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.585, 2.3, (1.68447, 53.68)),  # 1
    (22.605, 5.75, None),
    (41.517, 0.08, (1.514, 53)),
    (31.0, 1.8, (1.61797, 63.4)),
    (18.696, 8.04, None),  # 5
    (427.972, 1.7, (1.8042, 46.5)),
    (28.437, 0.08, (1.514, 53)),
    (23.478, 7.12, None),
    (42.076, 5.19, (1.68893, 31.16)),
    (-156.518, 26.86, None),  # 10
    (40.556, 2.0, (1.83481, 42.72)),
    (21.529, 0.01, (1.514, 42.8)),
    (21.529, 3.68, (1.5977, 51.25)),
    (-199.895, 6.07, None),
    (INF, 1.9, None),  # 15: stop
    (20.614, 6.63, (1.55421, 50.56)),
    (-26.708, 0.01, (1.514, 42.8)),
    (-26.708, 2.5, (1.83481, 42.72)),
    (-82.29, 1.0, None),
    (51.558, 1.94, (1.83481, 42.72)),  # 20
    (11.479, 0.01, (1.514, 42.8)),
    (11.479, 6.78, (1.497, 81.6)),
    (-26.044, 0.01, (1.514, 42.8)),
    (-26.044, 2.0, (1.78347, 45.49)),
    (60.275, 1.45, None),  # 25
    (1000.07, 4.25, (1.58313, 59.39)),
    (-24.363, 37.7, None),
    (INF, 1.9, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.626, 1.579e-05, -2.108e-09, -1.058e-12, 3.548e-14, -2.952e-17, -9.759e-21),
    8: (-4.25, 3.205e-05, -1.22e-07, 2.152e-10, -3.609e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 2.4e-05, 1.127e-07, 2.441e-09, 7.976e-12, 0.0, 0.0),
    27: (-13.833, -9.435e-05, 1.151e-06, -7.973e-09, 5.512e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9256059B2/example-6")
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

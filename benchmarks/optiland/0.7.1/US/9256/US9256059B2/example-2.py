"""US9256059B2/example-2: camera lens, 18 elements, 18.5 mm, f/3.6. Optiland 0.7.1.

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
    (56.894, 2.3, (1.72916, 54.67)),  # 1
    (23.175, 5.62, None),
    (44.129, 0.08, (1.514, 53)),
    (31.909, 1.8, (1.72916, 54.67)),
    (19.27, 7.64, None),  # 5
    (189.96, 1.7, (1.8042, 46.5)),
    (28.692, 0.08, (1.514, 53)),
    (23.892, 6.86, None),
    (40.196, 5.43, (1.68893, 31.16)),
    (-202.837, 26.95, None),  # 10
    (36.049, 2.0, (1.80518, 25.46)),
    (21.79, 0.01, (1.514, 42.8)),
    (21.79, 5.06, (1.64769, 33.84)),
    (148.319, 6.42, None),
    (INF, 1.9, None),  # 15: stop
    (21.2, 7.43, (1.497, 81.61)),
    (-27.461, 0.01, (1.514, 42.8)),
    (-27.461, 1.12, (1.72916, 54.67)),
    (-246.857, 2.33, None),
    (27.538, 1.0, (1.8042, 46.5)),  # 20
    (11.317, 0.01, (1.514, 42.8)),
    (11.317, 7.15, (1.497, 81.61)),
    (-23.878, 0.01, (1.514, 42.8)),
    (-23.878, 1.0, (1.72916, 54.67)),
    (51.442, 1.34, None),  # 25
    (1000.213, 3.95, (1.58313, 59.39)),
    (-28.052, 37.7, None),
    (INF, 1.9, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.732, 1.552e-05, -7.975e-09, 1.063e-11, 7.872e-15, -2.952e-17, -9.759e-21),
    8: (-3.902, 2.96e-05, -1.061e-07, 1.524e-10, -2.983e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 2.037e-05, 3.707e-07, -1.487e-09, 2.256e-11, 0.0, 0.0),
    27: (-14.275, -5.95e-05, 8.978e-07, -5.962e-09, 3.899e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9256059B2/example-2")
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

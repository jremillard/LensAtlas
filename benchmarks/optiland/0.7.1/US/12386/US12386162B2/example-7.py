"""US12386162B2/example-7: camera lens, 13 elements, 51.6 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.6 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-45.97401, 3.464, (1.6727, 32.2)),  # 1
    (49.6107, 3.386, (1.94595, 18)),
    (104.71966, 2.977, None),
    (-171.07801, 4.99, (1.72916, 54.6)),
    (-45.04067, 0.2, None),  # 5
    (34.58722, 0.1, (1.56093, 36.6)),
    (35.08925, 6.046, (1.804, 46.6)),
    (271.36284, 0.2, None),
    (30.75373, 7.301, (1.59319, 67.9)),
    (-109.57751, 1.5, (1.64769, 33.7)),  # 10
    (21.09749, 5.107, None),
    (INF, 10.322, None),  # 12: stop
    (INF, 2.7, None),
    (-23.42611, 1.1, (1.64769, 33.7)),
    (1293.8389, 0.2, None),  # 15
    (96.25206, 5.0, (1.77377, 47.2)),
    (-33.63182, 2.984, None),
    (-84.68095, 6.4, (1.49782, 82.6)),
    (-24.24361, 5.645, None),
    (-198.33414, 2.923, (1.94595, 18)),  # 20
    (-66.60448, 2.0, (1.64769, 33.7)),
    (-1255.7268, 2.962, None),
    (-53.07631, 2.0, (1.64769, 33.7)),
    (INF, 10.5, None),
    (INF, 1.6, (1.5168, 64.1)),  # 25
    (INF, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -9.44039e-07, -7.11276e-10, 1.77477e-12, -1.4909e-15),
    16: (0.0, -7.09863e-07, 1.39281e-08, -7.11118e-11, -9.85203e-14),
    17: (0.0, 1.29e-05, 1.77e-08, 4.64016e-11, -4.30856e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-7")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))

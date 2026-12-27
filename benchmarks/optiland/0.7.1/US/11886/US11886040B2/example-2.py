"""US11886040B2/example-2: camera lens, 8 elements, 16.2 mm, f/1.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.2 / 1.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (92.9472, 2.0, (1.83481, 42.7)),  # 1
    (29.4669, 10.27896, None),
    (123.44667, 3.0, (1.497, 81.5)),
    (31.81477, 34.64275, None),
    (196.66333, 16.162, (1.58313, 59.4)),  # 5
    (-49.56482, 0.5, None),
    (50.24087, 7.12352, (1.713, 53.9)),
    (896.72612, 13.31721, None),
    (INF, 15.33339, None),  # 9: stop
    (-21.54132, 3.0, (1.95906, 17.5)),  # 10
    (81.40668, 3.0, None),
    (172.11764, 10.0, (1.801, 35)),
    (-26.16021, 0.1, None),
    (36.14047, 8.0, (1.8061, 40.9)),
    (-63.78049, 1.71479, None),  # 15
    (-65.60343, 2.0, (1.95906, 17.5)),
    (-194.83998, 15.0, None),
    (INF, 3.6, (1.5168, 64.2)),
    (INF, 1.24704, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, -1.7900418e-07, -2.2606503e-06, -9.639782e-08, 1.1971687e-09),
    15: (0.0, 1.6944014e-06, 3.0543843e-06, -2.0263464e-07, 6.9299864e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11886040B2/example-2")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))

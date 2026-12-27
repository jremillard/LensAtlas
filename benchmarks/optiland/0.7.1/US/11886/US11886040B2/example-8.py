"""US11886040B2/example-8: camera lens, 8 elements, 16.8 mm, f/1.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.8 / 1.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.97057, 2.0, (1.83481, 42.7)),  # 1
    (28.23134, 17.58719, None),
    (112.953, 3.0, (1.72, 50.2)),
    (38.95661, 26.90056, None),
    (-464.01498, 20.0, (1.58313, 59.4)),  # 5
    (-51.46885, 0.5, None),
    (44.35132, 10.0, (1.755, 52.3)),
    (-319.69725, 7.0, None),
    (INF, 16.99804, None),  # 9: stop
    (-22.31631, 3.0, (1.92286, 18.9)),  # 10
    (62.08359, 3.0, None),
    (108.4712, 10.0, (1.801, 35)),
    (-28.13742, 0.1, None),
    (48.56699, 8.0, (1.8061, 40.9)),
    (-46.34674, 1.71479, None),  # 15
    (-73.2507, 2.0, (1.95906, 17.5)),
    (3430.06956, 15.0, None),
    (INF, 3.6, (1.5168, 64.2)),
    (INF, 3.06647, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 2.8676829e-05, -6.9069272e-06, 1.0716272e-07, -7.5124722e-09),
    15: (0.0, 3.38965e-05, 2.1968088e-06, -2.3263762e-07, 7.4935461e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11886040B2/example-8")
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

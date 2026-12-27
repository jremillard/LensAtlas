"""US9323031B2/example-1: wide-angle lens, 7 elements, 2.15 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 2.15 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.1794, 0.75, (1.7725, 49.6)),  # 1
    (3.7645, 1.1, None),
    (42.9119, 1.0, (1.7433, 49.33)),
    (2.9207, 1.35, None),
    (12.2269, 2.91, (1.95906, 17.47)),  # 5
    (-12.2269, 0.45, None),
    (18.923, 0.75, (1.92286, 20.88)),
    (3.5033, 0.1, None),
    (4.112, 2.87, (1.7432, 49.34)),
    (-4.112, 0.1, None),  # 10
    (INF, 0.92, None),  # 11: stop
    (9.2163, 2.38, (1.618, 63.33)),
    (-4.0051, 0.1, None),
    (-3.3924, 1.19, (1.92286, 20.88)),
    (-6.3206, 1.93, None),  # 15
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 0.33, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 4.20813e-02, -1.06367e-01, 1.944983e-01, -1.63667e-01, 5.985773e-02, 7.12292e-04, -5.580303e-03, -2.619656e-04, 7.23841e-04, -5.553937e-05, -6.643554e-06, -1.094144e-05, 1.049122e-07, 1.106608e-06, 7.42576e-08, -9.431533e-08, 9.951901e-09, 8.259134e-11),
    4: (0.0, 3.099364e-02, 1.246234e-03, -1.25194e-01, 3.580644e-01, -3.427789e-01, 6.81117e-02, 6.961185e-02, -9.488326e-03, -2.371498e-02, 5.266366e-03, -9.713105e-04, 2.150511e-03, 5.850954e-04, -7.599919e-04, -1.337233e-04, 1.447544e-04, -7.712842e-06, -4.120546e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323031B2/example-1")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))

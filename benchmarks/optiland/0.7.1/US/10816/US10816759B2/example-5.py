"""US10816759B2/example-5: camera lens, 9 elements, 12.32 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 12.32 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.9916, 0.9998, (1.59551, 39.24)),  # 1
    (9.1462, 2.186, None),
    (19.1908, 2.5, (1.56867, 58.27)),
    (8.2492, 8.3919, None),
    (31.3899, 5.1204, (1.8515, 40.78)),  # 5
    (-15.8833, 1.0098, (1.51742, 52.43)),
    (80.9349, 10.0685, None),
    (INF, 1.0843, None),  # 8: stop
    (19.135, 3.9659, (1.6993, 51.11)),
    (-47.6524, 0.6445, None),  # 10
    (-58.856, 0.9998, (1.84666, 23.78)),
    (15.6119, 1.0008, None),
    (INF, 3.9399, (1.6516, 58.55)),
    (-8.985, 0.9998, (1.79952, 42.24)),
    (-18.4669, 0.1, None),  # 15
    (27.5306, 2.9227, (1.7725, 49.6)),
    (-73.4995, 13.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 3.1789, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    3: (0.0, 7.2299598e-05, 2.3642596e-05, -4.8252301e-06, -5.7184196e-07, 2.4702077e-07, -8.2909959e-09, -6.591231e-09, 7.3598348e-10, 8.6480882e-11, -1.6826637e-11, -3.3615211e-13, 1.9044946e-13, -4.2971275e-15, -1.092642e-15, 5.1962793e-17, 2.5384292e-18, -1.6357577e-19),
    4: (0.0, -4.4954565e-04, 6.0305732e-04, -2.9397739e-04, 3.5858875e-05, 1.7194254e-05, -5.7082924e-06, -8.7689308e-08, 2.3300229e-07, -1.5300831e-08, -4.6812644e-09, 4.9593338e-10, 5.0898146e-11, -6.8219051e-12, -2.8762632e-13, 4.504817e-14, 6.6354316e-16, -1.1683294e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10816759B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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

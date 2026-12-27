"""US9531942B2/example-1: camera lens, 10 elements, 56.74 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 56.74 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (118.04, 2.45, (1.6968, 55.5)),  # 1
    (226.17, 0.15, None),
    (39.651, 6.2, (1.497, 81.6)),
    (122.61, 0.15, None),
    (33.611, 5.1, (1.497, 81.6)),  # 5
    (66.54, 0.15, None),
    (24.239, 9.93, (1.497, 81.6)),
    (33.111, 0.75, None),
    (40.57, 1.19, (1.68893, 31.2)),
    (14.632, 5.82, None),  # 10
    (INF, 9.8, None),  # 11: stop
    (-25.211, 4.15, (1.8061, 40.9)),
    (-39.046, 0.21, None),
    (155.76, 6.71, (1.883, 40.8)),
    (-16.669, 1.08, (1.64769, 33.8)),  # 15
    (23.016, 6.43, (1.883, 40.8)),
    (130.66, 0.84, None),
    (83.297, 2.12, (2.00069, 25.5)),
    (248.43, 10.0, None),
    (INF, 2.8, (1.5168, 64.2)),  # 20
    (INF, 2.29917, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    12: (-1.0, -5.4390191e-06, 7.6906609e-06, -1.9892955e-06, 1.3009389e-07, 2.1383723e-09, -3.5100915e-10, -2.3107027e-11, -3.4335228e-13, 5.0905398e-14, 5.4740741e-15, 3.1623233e-16, 9.8821792e-18, -2.9640085e-19, -8.1938746e-20, -8.9348387e-21, -7.6842542e-22, -5.8823241e-23, -4.2010122e-24),
    13: (-1.0, 2.0197209e-05, 4.6316479e-06, 1.2763791e-06, -1.098286e-07, -9.4499747e-10, 3.6819654e-10, 2.2509649e-11, 2.7190007e-13, -5.8050703e-14, -6.2170865e-15, -3.8573259e-16, -1.6015358e-17, -2.0425376e-19, 4.2635187e-20, 5.9320562e-21, 5.4278679e-22, 4.213798e-23, 2.9861951e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9531942B2/example-1")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))

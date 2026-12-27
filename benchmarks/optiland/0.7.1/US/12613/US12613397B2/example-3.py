"""US12613397B2/example-3: camera lens, 14 elements, 56.72 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 56.72 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (10890.6716, 1.7, (1.5927, 35.45)),  # 1
    (55.4646, 3.6204, None),
    (59.8804, 3.7388, (1.95375, 32.32)),
    (105.0181, 16.14, None),
    (48.5178, 4.0865, (2.0509, 26.94)),  # 5
    (269.5101, 1.8839, None),
    (59.9189, 4.422, (1.55032, 75.5)),
    (-184.7148, 1.3, (1.7888, 28.43)),
    (50.416, 4.3915, None),
    (INF, 7.7511, None),  # 10: stop
    (-63.8786, 3.4429, (1.76709, 49.2)),
    (-31.8061, 0.5532, None),
    (-32.2619, 1.3, (1.5927, 35.45)),
    (20.97, 12.6784, (1.55032, 75.5)),
    (-24.3899, 0.7002, None),  # 15
    (-23.6114, 1.22, (1.7888, 28.43)),
    (52.4159, 7.5722, (1.92119, 23.96)),
    (-37.3236, 2.1, None),
    (65.8872, 8.7921, (1.8707, 40.73)),
    (-49.9272, 1.42, (1.5927, 35.45)),  # 20
    (41.4305, 5.3311, None),
    (-112.0373, 1.3, (1.51742, 52.15)),
    (-521.7952, 3.1942, None),
    (-184.9883, 2.6988, (1.68948, 31.02)),
    (INF, 17.6756, None),  # 25
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.1069, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (0.0, -1.0268276e-05, 1.0054937e-08, -9.7163327e-10, 1.9966588e-11, -2.4884664e-13, 1.9156575e-15, -9.1024204e-18, 2.4286346e-20, -2.8150671e-23),
    12: (0.0, -3.276403e-06, -1.7260697e-09, -3.4346518e-10, 6.1383813e-12, -6.7212144e-14, 4.6024758e-16, -2.0694433e-18, 5.4484028e-21, -6.4892015e-24),
    24: (0.0, -3.2738226e-05, 3.7940694e-08, -2.8463712e-10, 2.8366374e-12, -1.8493913e-14, 7.6676513e-17, -1.8910539e-19, 2.5275398e-22, -1.4103085e-25),
    25: (0.0, -2.7711425e-05, 5.1580374e-09, 3.2239054e-10, -3.0752597e-12, 1.8154324e-14, -6.7224207e-17, 1.5285685e-19, -1.9429292e-22, 1.0530608e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12613397B2/example-3")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
